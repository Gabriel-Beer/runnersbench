#!/usr/bin/env python3
"""Time a cold build of PostHog's production image with buildx, the Docker build in RunsOn's runner
benchmark (https://runs-on.com/benchmarks/, .github/workflows/docker.yml in runs-on-demo/benchmark-public).

PostHog is fetched at the same commit, untimed by the build, and built with nothing cached and the
result kept only in the build cache, as RunsOn's docker/build-push-action step does with outputs: type=cacheonly.

  docker.py build                              fetch PostHog and build it; writes docker.json
  docker.py merge <docker dir> <results dir>   attach each docker.json to its runner's result.json
"""

import glob
import json
import os
import shutil
import subprocess
import sys
import time

TEMP = os.environ.get("RUNNER_TEMP", "/tmp")
POSTHOG_SHA = "ba81ecf8f5bccbaee4ec5a1613780e0acfd7585b"
# analyze.py only counts results that name this image, so builds of an earlier image never mix in.
IMAGE = f"PostHog/posthog@{POSTHOG_SHA}"


def run(*cmd, cwd=None):
    proc = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    if proc.returncode:
        # The stored error keeps only the end, so the job log gets enough to see the cause.
        print("\n".join(proc.stderr.splitlines()[-300:]), file=sys.stderr)
        raise RuntimeError(f"{' '.join(cmd[:3])} exited {proc.returncode}: {proc.stderr[-600:]}")


def build():
    result = {"image": IMAGE}
    path = os.path.join(TEMP, "posthog")
    shutil.rmtree(path, ignore_errors=True)
    os.makedirs(path)
    try:
        start = time.monotonic()
        run("git", "init", "-q", cwd=path)
        run("git", "fetch", "-q", "--depth=1", "--no-tags", "https://github.com/PostHog/posthog.git", POSTHOG_SHA, cwd=path)
        run("git", "checkout", "-q", "--detach", "FETCH_HEAD", cwd=path)
        result["fetch_seconds"] = time.monotonic() - start
        start = time.monotonic()
        run("docker", "buildx", "build", "--progress=plain", "--output", "type=cacheonly", "--provenance=false", "--sbom=false", path)
        result["build_seconds"] = time.monotonic() - start
    except Exception as e:
        result["error"] = str(e)
    with open(os.path.join(TEMP, "docker.json"), "w") as f:
        json.dump({**result, "slug": os.environ["BENCH_SLUG"], "rep": int(os.environ["BENCH_REP"])}, f)
    print(json.dumps(result, indent=2))


def merge(docker_dir, results_dir):
    # A single downloaded artifact lands in the directory itself rather than a subdirectory, so search at any depth.
    found = {}
    for path in glob.glob(os.path.join(docker_dir, "**", "docker.json"), recursive=True):
        docker = json.load(open(path))
        found[(docker.pop("slug"), docker.pop("rep"))] = docker
    for path in glob.glob(os.path.join(results_dir, "**", "result.json"), recursive=True):
        with open(path) as f:
            result = json.load(f)
        spec = result.get("spec", {})
        if spec.get("os") == "macos" or "buildkite" in spec or spec.get("docker") is False:
            continue
        docker = found.get((spec.get("slug"), spec.get("rep")), {"error": "the docker job didn't finish"})
        result.setdefault("benchmarks", {})["docker"] = docker
        with open(path, "w") as f:
            json.dump(result, f, indent=2)


if __name__ == "__main__":
    command, *args = sys.argv[1:]
    {"build": build, "merge": merge}[command](*args)
