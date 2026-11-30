# Runner benchmark report

Benchmark version 5. 108 samples from 17 workflow run(s). Benchmark values are medians across samples, with the lowest to highest sample in brackets; the best median in each column is bold.

## Runners

| Provider | Label | CPU | vCPUs | Memory (GiB) | Disk (GB) | Virtualization | Location | Network | Samples |
|---|---|---|---|---|---|---|---|---|---|
| avrea | `avrea-ubuntu-24.04-arm-4-vcpu` | - | 4 | 14.7 | 155 | vm-other | Helsinki, FI | AS209378 Inios Oy | 3 |
| blacksmith | `blacksmith-4vcpu-ubuntu-2404-arm` | Ampere-1a | 4 | 11.7 | 133 | – | Phoenix, US | AS20454 SECURED SERVERS LLC | 3 |
| depot | `depot-ubuntu-24.04-arm-4` | Neoverse-V2 | 4 | 15.6 | 156 | qemu | Ashburn, US | AS14618 Amazon.com, Inc. | 3 |
| flamewill | `flamewill-4vcpu-16gb-ubuntu-2404` | Neoverse-V1<br>Neoverse-V2 | 4 | 15.3 | 190 | – | Stockholm, SE | AS16509 Amazon.com, Inc. | 3 |
| github | `ubuntu-24.04-arm` | Neoverse-N2 | 4 | 15.6 | 155 | microsoft | Moses Lake, US | AS8075 Microsoft Corporation | 3 |
| ubicloud | `ubicloud-standard-4-arm` | Neoverse-N1 | 4 | 11.6 | 155 | – | Falkenstein, DE | AS24940 Hetzner Online GmbH | 3 |
| warpbuild | `warp-ubuntu-2404-arm64-4x` | Neoverse-V2 | 4 | 15.3 | 155 | amazon | Ashburn, US | AS14618 Amazon.com, Inc. | 3 |
| avrea | `avrea-macos-26-8-vcpu` | Apple M5 Max (Virtual) | 8 | 24.0 | 361 | apple | Helsinki, FI | AS209378 Inios Oy | 3 |
| bitrise | `bitrise-runner-macos-26` | Apple M5 Pro (Virtual) | 9 | 27.0 | 302 | apple | Chicago, US | AS36480 Bitrise | 3 |
| blacksmith | `blacksmith-6vcpu-macos-26` | Apple M5 Max (Virtual) | 6 | 24.0 | 438 | apple | San Jose, US | AS402960 MACWEB | 3 |
| depot | `depot-macos-26` | Apple M4 (Virtual) | 8 | 20.0 | 424 | apple | Ashburn, US | AS14618 Amazon.com, Inc. | 3 |
| github | `macos-26` | Apple M1 (Virtual) | 3 | 7.0 | 343 | apple | San Jose, US | AS8075 Microsoft Corporation | 3 |
| groundbox | `groundbox-macos` | Apple M6 (Virtual) | 12 | 12.0 | 139 | apple | Martinez, US | AS7922 Comcast Cable Communications, LLC | 3 |
| luxor | `luxor-macos-26-small` | Apple M4 Pro (Virtual) | 4 | 8.0 | 449 | apple | Seattle, US | AS19538 Luxor | 3 |
| warpbuild | `warp-macos-26-arm64-6x` | Apple M5 Pro (Virtual) | 6 | 22.0 | 424 | apple | Las Vegas, US | AS395337 MacStadium, Inc. | 3 |
| avrea | `avrea-ubuntu-24.04-4-vcpu` | AMD EPYC 4585PX 16-Core Processor | 4 | 14.7 | 156 | kvm | Roubaix, FR | AS16276 OVH SAS | 3 |
| bitrise | `bitrise-runner-linux-x64` | AMD EPYC-Genoa Processor | 4 | 15.6 | 155 | kvm | Amsterdam, NL | AS36480 Bitrise | 3 |
| blacksmith | `blacksmith-4vcpu-ubuntu-2404` | AMD EPYC | 4 | 15.4 | 161 | kvm | Phoenix, US | AS20454 SECURED SERVERS LLC | 3 |
| boat | `boat` | AMD EPYC 4585PX 16-Core Processor | 4 | 7.8 | 84 | kvm | Strasbourg, FR | AS16276 OVH SAS | 3 |
| buildkite | `buildkite-linux-amd64-4x16` | AMD EPYC | 4 | 15.7 | 101 | kvm + container | Ashburn, US | AS401483 Namespace Labs | 3 |
| celesto | `celesto-large` | AMD Ryzen 9 9950X 16-Core Processor<br>Intel(R) Xeon(R) Platinum 8375C CPU @ 2.90GHz | 4 | 14.5 | 59 | kvm | Ashburn, US | AS14618 Amazon.com, Inc. | 3 |
| checklane | `checklane-4vcpu-ubuntu-2404` | AMD Ryzen 9 9950X | 4 | 15.6 | 169 | kvm | London, GB | AS212027 PebbleHost Ltd | 3 |
| depot | `depot-ubuntu-24.04-4` | AMD EPYC 9R45 96-Core Processor | 4 | 15.6 | 156 | kvm | Ashburn, US | AS14618 Amazon.com, Inc. | 3 |
| github | `ubuntu-24.04` | AMD EPYC 7763 64-Core Processor<br>Intel(R) Xeon(R) 6975P-C<br>Intel(R) Xeon(R) Platinum 8370C CPU @ 2.80GHz | 4 | 15.6 | 155 | microsoft | Phoenix, US | AS8075 Microsoft Corporation | 3 |
| groundbox | `groundbox-4vcpu` | AMD EPYC | 4 | 15.6 | 63 | kvm | Warrenton, US | AS16276 OVH SAS | 3 |
| homemade | `homemade-small` | AMD EPYC | 4 | 7.8 | 32 | kvm | Gravelines, FR | AS16276 OVH SAS | 3 |
| instabox | `instabox-medium` | AMD EPYC | 4 | 7.8 | 21 | kvm | Boardman, US | AS16509 Amazon.com, Inc. | 3 |
| luxor | `luxor-ubuntu-medium-4c-8g` | AMD Ryzen 9 9950X 16-Core Processor | 4 | 7.8 | 156 | kvm | Seattle, US | AS19538 Luxor | 3 |
| monkci | `monkci-ubuntu-24.04-4` | AMD EPYC 9B45 | 4 | 14.6 | 144 | google | North Charleston, US | AS396982 Google LLC | 3 |
| namespace | `nscloud-ubuntu-24.04-amd64-4x8` | AMD EPYC | 4 | 7.8 | 68 | kvm + container | Ashburn, US | AS401483 Namespace Labs | 3 |
| runcloud | `runcloud-standard-4` | AMD EPYC | 4 | 17.2 | 42 | – | Falkenstein, DE | AS24940 Hetzner Online GmbH | 3 |
| runjob | `puzl-ubuntu-24.04` | AMD EPYC 7502 32-Core Processor | 12 | 30.7 | 158 | kvm | Tallinn, EE | AS57063 GPU Computing OU | 3 |
| runloft | `runloft-ubuntu-24.04-4cpu` | AMD EPYC | 4 | 12.0 | 19 | – | Wheaton, US | AS13335 Cloudflare, Inc. | 3 |
| starsling | `starsling-ubuntu-24.04` | AMD EPYC 9655P 96-Core Processor | 5 | 15.1 | 541 | kvm | Ashburn, US | AS398465 Rackdog, LLC | 3 |
| ubicloud | `ubicloud-standard-4` | AMD Ryzen 9 7950X3D 16-Core Processor | 4 | 15.6 | 155 | kvm | Falkenstein, DE | AS24940 Hetzner Online GmbH | 3 |
| warpbuild | `warp-ubuntu-2404-x64-4x` | AMD Ryzen 9 9950X 16-Core Processor | 4 | 15.6 | 265 | kvm | Chicago, US | AS398418 WarpBuild | 3 |

## Benchmarks

| Provider | Label | Queue (s) | Package install (s) | CPU 1 thread (events/s) | CPU all threads (events/s) | Memory (MiB/s) | Seq read (MB/s) | Seq write (MB/s) | 4k rand read (IOPS) | 4k rand write (IOPS) | fsync writes (/s) | Download (MB/s) | Cache save 1 GB (s) | Cache restore 1 GB (s) | Docker build, no cache (s) | Docker build, cached (s) | Redis build (s) | $ per Redis build |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| avrea | `avrea-ubuntu-24.04-arm-4-vcpu` | 14.0 (13.0 to 15.0) | 4.0 (3.9 to 4.1) | **13,494 (13,484 to 13,522)** | **50,072 (49,003 to 50,179)** | **54,601 (54,599 to 54,615)** | 32,043 (31,435 to 33,516) | **26,871 (25,775 to 26,918)** | 99,126 (85,697 to 100,594) | 111,889 (111,776 to 111,914) | 4,136 (3,976 to 4,237) | 327 (301 to 333) | 3.2 (2.9 to 3.2) | 2.5 (2.3 to 2.7) | 8.8 (8.8 to 10.7) | 5.0 (5.0 to 5.1) | 19.2 (19.1 to 19.2) | $0.0080 |
| blacksmith | `blacksmith-4vcpu-ubuntu-2404-arm` | 10.0 (10.0 to 11.0) | 13.8 (10.8 to 14.1) | 931 (930 to 932) | 3,658 (3,658 to 3,669) | 26,337 (26,294 to 26,367) | 1,746 (1,600 to 1,835) | 893 (765 to 1,031) | 247,450 (243,199 to 248,463) | 96,651 (96,278 to 100,106) | 11,784 (11,643 to 12,128) | 299 (212 to 314) | 4.6 (4.3 to 4.8) | 4.9 (4.4 to 5.1) | 14.0 (13.5 to 16.2) | 7.3 (7.0 to 7.4) | 49.6 (48.6 to 49.9) | $0.0050 |
| depot | `depot-ubuntu-24.04-arm-4` | **1.0 (1.0 to 2.0)** | 8.2 (5.1 to 8.4) | 3,335 (3,318 to 3,359) | 13,160 (13,137 to 13,164) | 26,564 (26,476 to 26,608) | 7,852 (7,570 to 8,130) | 11,804 (11,803 to 12,166) | 295,891 (295,407 to 301,336) | 300,886 (293,976 to 303,990) | 72,010 (70,810 to 73,478) | 488 (455 to 515) | 4.3 (3.7 to 4.9) | 2.6 (2.5 to 3.3) | 17.6 (17.6 to 18.0) | 3.9 (3.7 to 4.9) | 39.7 (39.6 to 40.2) | $0.0080 ($0.0080 to $0.0082)\* |
| flamewill | `flamewill-4vcpu-16gb-ubuntu-2404` | 39.0 (39.0 to 43.0) | 16.2 (14.0 to 18.8) | 3,016 (3,014 to 3,332) | 11,992 (11,991 to 13,296) | 20,465 (20,427 to 26,417) | 315 (315 to 472) | 151 (151 to 226) | 69,697 (67,092 to 69,710) | 33,539 (33,539 to 33,545) | 8,262 (8,075 to 20,551) | 689 (224 to 737) | 9.2 (4.0 to 9.3) | 4.9 (4.0 to 5.0) | 9.3 (9.2 to 9.6) | 4.8 (4.8 to 5.1) | 54.0 (39.2 to 56.0) | $0.0022 |
| github | `ubuntu-24.04-arm` | 5.0 (5.0 to 6.0) | 17.1 (14.9 to 24.3) | 3,960 (3,955 to 3,960) | 15,746 (15,739 to 15,749) | 27,776 (27,663 to 27,894) | 414 (413 to 414) | 352 (321 to 353) | 19,555 (19,542 to 19,639) | 19,570 (19,555 to 19,599) | 3,767 (2,247 to 4,661) | 339 (235 to 418) | 5.3 (5.2 to 5.6) | 7.9 (7.3 to 9.4) | 21.8 (21.7 to 29.5) | 11.9 (11.5 to 14.3) | 45.1 (43.3 to 54.1) | $0.0080\* |
| ubicloud | `ubicloud-standard-4-arm` | 22.0 (20.0 to 26.0) | 21.0 (20.2 to 21.2) | 3,340 (3,335 to 3,341) | 13,260 (13,239 to 13,314) | 15,115 (15,098 to 15,153) | 1,035 (1,028 to 1,038) | 994 (986 to 1,000) | 99,644 (95,848 to 100,894) | 85,137 (84,164 to 88,165) | 3,965 (3,543 to 4,129) | 210 (169 to 214) | 10.9 (10.7 to 11.1) | 13.1 (12.5 to 13.5) | 37.3 (35.7 to 39.4) | 15.3 (15.3 to 15.5) | 64.9 (63.9 to 66.4) | $0.0050 |
| warpbuild | `warp-ubuntu-2404-arm64-4x` | 6.0 (6.0 to 20.0) | 23.4 (20.2 to 26.2) | 3,334 (3,323 to 3,335) | 13,267 (13,265 to 13,276) | 26,636 (26,412 to 26,646) | 315 (315 to 315) | 315 (315 to 315) | 4,197 (4,197 to 4,198) | 4,198 (4,198 to 4,198) | 537 (518 to 538) | 681 (646 to 748) | 3.5 (3.2 to 3.9) | 4.7 (4.2 to 6.3) | 17.3 (17.1 to 19.0) | 9.3 (9.2 to 9.3) | 42.9 (41.4 to 43.3) | $0.0060 |
| avrea | `avrea-macos-26-8-vcpu` | 26.0 (25.0 to 36.0) | 4.0 (4.0 to 4.1) | – | – | 34,384 (34,082 to 34,415) | 17,862 (17,807 to 18,043) | 17,914 (17,805 to 17,948) | 102,157 (101,955 to 102,991) | 62,841 (62,297 to 63,234) | – | 407 (221 to 416) | 3.4 (3.2 to 3.5) | 2.8 (2.7 to 2.8) | – | – | 13.5 (13.5 to 13.6) | $0.0187 |
| bitrise | `bitrise-runner-macos-26` | 32.0 (30.0 to 33.0) | 11.2 (9.0 to 11.3) | – | – | 32,243 (32,129 to 34,488) | 9,896 (9,426 to 10,720) | 9,805 (9,439 to 11,342) | 70,760 (70,350 to 96,399) | 34,334 (33,549 to 50,799) | – | 479 (369 to 515) | 8.1 (6.9 to 8.8) | 6.2 (4.5 to 7.4) | – | – | 14.9 (12.7 to 15.1) | $0.0300\* |
| blacksmith | `blacksmith-6vcpu-macos-26` | 22.0 (20.0 to 26.0) | 2.8 (2.6 to 2.9) | – | – | 31,646 (30,297 to 32,228) | 12,875 (12,095 to 13,028) | 4,491 (2,620 to 12,335) | 49,831 (48,032 to 60,578) | 25,721 (25,467 to 26,304) | – | 178 (143 to 213) | 2.6 (2.6 to 3.0) | 3.8 (3.6 to 4.0) | – | – | 15.0 (13.9 to 16.6) | $0.0800 |
| depot | `depot-macos-26` | 6.0 (6.0 to 714) | 4.9 (4.9 to 5.1) | – | – | 33,454 (33,445 to 33,516) | 2,600 (2,584 to 2,621) | 1,312 (1,304 to 1,317) | 43,921 (43,749 to 44,586) | 21,781 (21,656 to 21,907) | – | 562 (547 to 563) | 4.0 (3.9 to 4.0) | 3.3 (3.2 to 3.4) | – | – | 15.4 (15.3 to 15.7) | $0.0213\* |
| github | `macos-26` | 4.0 | 7.6 (7.5 to 8.5) | – | – | 21,817 (20,968 to 23,734) | 9,451 (8,554 to 11,019) | 7,326 (6,414 to 10,018) | 48,561 (39,773 to 58,068) | 25,076 (19,023 to 26,067) | – | 210 (171 to 249) | 12.6 (11.4 to 13.9) | 20.7 (14.9 to 20.8) | – | – | 32.2 (28.1 to 33.5) | $0.0620 |
| groundbox | `groundbox-macos` | 20.0 (20.0 to 192) | 5.6 (5.2 to 7.0) | – | – | 36,179 (36,166 to 36,279) | 13,863 (13,547 to 13,952) | 12,429 (11,703 to 13,392) | 113,277 (112,680 to 113,323) | 57,985 (44,269 to 58,669) | – | 40.2 (22.9 to 60.8) | 4.7 (4.6 to 4.8) | 2.8 (2.7 to 3.0) | – | – | **12.1 (11.9 to 12.5)** | $0.0108 ($0.0100 to $0.0108) |
| luxor | `luxor-macos-26-small` | 27.0 (26.0 to 27.0) | 5.0 (4.9 to 5.5) | – | – | 30,492 (30,480 to 33,277) | 13,664 (13,620 to 16,997) | 11,752 (11,736 to 14,804) | 97,353 (96,827 to 134,244) | 59,069 (58,430 to 77,339) | – | 241 (104 to 307) | 4.0 (2.9 to 4.0) | 3.5 (2.6 to 3.6) | – | – | 19.7 (18.7 to 20.3) | $0.0267 ($0.0253 to $0.0280) |
| warpbuild | `warp-macos-26-arm64-6x` | 27.0 | 4.1 (4.1 to 4.2) | – | – | 32,777 (32,677 to 33,066) | 8,070 (7,894 to 8,184) | 7,423 (6,622 to 8,663) | 16,240 (16,036 to 16,288) | 9,023 (8,771 to 9,054) | – | 218 (196 to 270) | 4.7 (4.3 to 5.3) | 26.6 (25.3 to 28.1) | – | – | 14.2 (14.1 to 14.4) | $0.0800 |
| avrea | `avrea-ubuntu-24.04-4-vcpu` | 8.0 (8.0 to 9.0) | 3.2 (2.9 to 3.3) | 6,757 (6,718 to 6,764) | 26,913 (26,865 to 26,914) | 42,267 (42,257 to 42,281) | 18,264 (15,837 to 19,055) | 10,367 (10,188 to 10,994) | 80,800 (80,456 to 213,814) | 183,136 (95,240 to 197,068) | 27,973 (25,883 to 29,707) | 570 (518 to 609) | 8.0 (7.9 to 8.4) | 2.8 (2.4 to 2.9) | 10.6 (10.5 to 10.8) | 4.8 (4.7 to 4.9) | 22.4 (22.3 to 22.5) | $0.0031 |
| bitrise | `bitrise-runner-linux-x64` | 32.0 (30.0 to 32.0) | 10.0 (8.7 to 10.2) | 5,110 (5,008 to 5,126) | 10,678 (10,493 to 10,717) | 34,514 (32,999 to 34,577) | **41,731 (40,293 to 42,945)** | 4,277 (4,094 to 5,661) | 171,933 (149,656 to 184,860) | 157,800 (152,008 to 169,608) | 4,328 (3,163 to 6,259) | 183 (121 to 494) | 10.5 (8.0 to 11.2) | 5.8 (4.6 to 7.0) | 12.2 | – | 41.7 (41.2 to 44.4) | $0.0125\* |
| blacksmith | `blacksmith-4vcpu-ubuntu-2404` | 7.0 (7.0 to 8.0) | 30.7 (11.6 to 37.6) | 6,639 (6,500 to 6,760) | 26,299 (25,071 to 26,377) | 41,155 (39,115 to 41,190) | 6,730 (6,548 to 12,774) | 1,963 (1,445 to 2,219) | 774,092 (745,618 to 816,420) | 396,957 (387,566 to 507,320) | 53,546 (45,874 to 59,848) | 468 (443 to 482) | 2.2 (2.1 to 2.2) | 2.1 (2.0 to 2.2) | **6.9 (6.6 to 7.3)** | 3.5 (3.3 to 3.7) | 25.3 (23.4 to 26.5) | $0.0080 |
| boat | `boat` | 7.0 | 5.4 (5.1 to 6.0) | 6,423 (6,312 to 6,460) | 25,529 (25,298 to 25,645) | 39,253 (38,751 to 39,320) | 17,345 (16,453 to 19,722) | 8,128 (7,241 to 8,904) | 688,022 (584,554 to 711,957) | 299,970 (264,376 to 311,764) | 49,659 (42,762 to 50,510) | 282 (252 to 431) | 12.5 (10.3 to 59.8) | 1.9 (1.6 to 2.0) | 40.3 (34.5 to 42.0) | – | 24.5 (24.3 to 27.4) | $0.0003 ($0.0003 to $0.0003)\* |
| buildkite | `buildkite-linux-amd64-4x16` | 5.2 (5.1 to 5.2) | 4.2 (2.9 to 4.7) | 6,958 (6,915 to 6,958) | 27,294 (26,946 to 27,481) | 42,602 (42,451 to 42,771) | 6,012 (5,920 to 6,096) | 3,463 (3,277 to 3,662) | 639,168 (636,946 to 641,761) | 570,057 (562,742 to 588,735) | 69,897 (67,628 to 72,349) | 643 (518 to 671) | 8.5 (7.8 to 11.9) | 10.0 (9.3 to 10.5) | – | – | 21.9 (21.8 to 22.3) | $0.0059 ($0.0059 to $0.0061)\* |
| celesto | `celesto-large` | 10.0 (8.0 to 10.0) | 4.9 (4.1 to 8.6) | 6,653 (2,854 to 6,658) | 25,938 (11,585 to 25,948) | 40,998 (22,437 to 41,117) | 12,030 (4,289 to 13,575) | 7,146 (4,693 to 7,989) | 835,195 (336,672 to 840,683) | **661,274 (253,576 to 666,042)** | 32,276 (17,739 to 32,935) | 376 (363 to 519) | 5.3 (5.2 to 5.3) | 4.1 (3.1 to 4.1) | 27.5 (25.6 to 42.2) | 8.9 (8.8 to 9.3) | 25.5 (25.3 to 57.4) | **$0.0006 ($0.0006 to $0.0013)** |
| checklane | `checklane-4vcpu-ubuntu-2404` | 7.0 (6.0 to 7.0) | 3.9 (2.7 to 5.1) | 6,994 (6,947 to 6,998) | 27,514 (27,314 to 27,576) | 43,309 (42,784 to 43,431) | 28,092 (26,536 to 31,536) | 14,591 (14,067 to 14,756) | **842,810 (824,421 to 960,388)** | 596,726 (560,429 to 655,478) | **109,983 (81,988 to 122,275)** | 142 (133 to 211) | 2.3 (2.2 to 2.6) | 2.3 (2.2 to 2.3) | 8.2 (7.7 to 9.2) | 4.4 (4.3 to 4.8) | 24.7 (24.5 to 25.1) | $0.0017 ($0.0017 to $0.0017) |
| depot | `depot-ubuntu-24.04-4` | **1.0 (1.0 to 12.0)** | 3.1 (3.0 to 3.2) | 5,592 (5,582 to 5,603) | 21,992 (21,927 to 22,024) | 34,627 (34,483 to 34,668) | 10,491 (3,849 to 11,139) | 14,953 (13,590 to 18,290) | 478,963 (126,050 to 518,225) | 469,701 (277,334 to 496,360) | 93,537 (50,493 to 96,181) | 661 (572 to 719) | 4.0 (3.9 to 4.1) | 2.1 (2.0 to 2.1) | 15.2 (15.1 to 15.3) | **3.1 (2.9 to 3.8)** | 26.3 (25.7 to 26.5) | $0.0054 ($0.0052 to $0.0054)\* |
| github | `ubuntu-24.04` | 3.0 | 12.6 (11.9 to 24.2) | 3,311 (2,979 to 3,678) | 6,950 (6,211 to 8,213) | 27,300 (25,575 to 40,989) | 414 (414 to 472) | 414 (226 to 414) | 19,592 (19,579 to 68,882) | 19,573 (19,572 to 33,546) | 3,951 (3,523 to 6,126) | 554 (200 to 638) | 4.5 (4.4 to 4.6) | 6.2 (4.5 to 8.8) | 24.4 (15.5 to 29.6) | 13.9 (13.6 to 13.9) | 66.7 (56.9 to 67.8) | $0.0240 ($0.0120 to $0.0240)\* |
| groundbox | `groundbox-4vcpu` | 6.0 | **2.2 (2.1 to 2.4)** | 6,887 (6,861 to 6,911) | 26,797 (26,655 to 26,820) | 42,190 (41,786 to 42,405) | 6,169 (5,653 to 8,412) | 1,569 (1,390 to 2,135) | 419,354 (407,867 to 430,652) | 383,525 (383,331 to 423,974) | 60,910 (58,079 to 63,611) | 60.6 (54.9 to 97.8) | **1.8 (0.7 to 1.9)** | **1.3 (1.3 to 1.3)** | 10.2 (8.7 to 11.6) | 7.0 (5.3 to 7.6) | 25.1 (24.0 to 25.2) | $0.0026 ($0.0025 to $0.0026) |
| homemade | `homemade-small` | 6.0 | 13.4 (8.7 to 15.3) | 5,413 (5,392 to 5,506) | 20,600 (20,478 to 21,314) | 38,075 (37,866 to 38,381) | 5,560 (4,589 to 6,685) | 1,207 (1,189 to 1,357) | 279,048 (265,003 to 292,796) | 178,532 (166,666 to 237,437) | 29,679 (26,530 to 33,129) | 43.7 (43.0 to 51.4) | 5.4 (4.4 to 5.5) | 3.6 (3.0 to 3.9) | 16.0 (14.6 to 17.3) | 10.4 | 32.9 (29.8 to 33.0) | $0.0003 ($0.0003 to $0.0003)\* |
| instabox | `instabox-medium` | 400 (87.0 to 755) | 10.3 (10.0 to 10.6) | 5,068 (5,060 to 5,085) | 19,588 (19,556 to 19,710) | 30,164 (30,113 to 31,190) | 1,690 (1,495 to 2,325) | 1,025 (754 to 1,085) | 171,382 (157,406 to 180,897) | 96,734 (91,221 to 139,349) | 1,552 (1,032 to 2,432) | 303 (268 to 406) | 71.2 (54.1 to 71.3) | 23.6 (20.6 to 24.2) | 28.8 (25.7 to 45.2) | 19.3 (19.2 to 22.9) | 40.5 (33.8 to 40.6) | $0.0004 ($0.0003 to $0.0004)\* |
| luxor | `luxor-ubuntu-medium-4c-8g` | 7.0 | 2.4 (2.3 to 2.4) | 6,860 (6,665 to 6,914) | 26,776 (25,991 to 27,134) | 42,322 (41,087 to 42,987) | 39,514 (33,736 to 42,559) | 16,233 (16,072 to 16,400) | 649,158 (590,676 to 665,446) | 585,207 (496,974 to 640,183) | 31,174 (28,950 to 32,931) | 452 (326 to 618) | 3.6 (3.4 to 3.7) | 1.7 (1.6 to 1.9) | 11.1 (10.7 to 11.3) | 5.2 (4.9 to 5.2) | 23.8 (23.5 to 24.3) | $0.0032 ($0.0032 to $0.0033) |
| monkci | `monkci-ubuntu-24.04-4` | 9.0 | 10.4 (9.7 to 11.4) | 5,109 (5,098 to 5,111) | 10,681 (10,662 to 10,699) | 31,620 (31,562 to 31,717) | 367 (367 to 367) | 367 (365 to 367) | 3,830 (3,825 to 3,834) | 3,827 (3,826 to 3,835) | 829 (784 to 920) | 611 (426 to 625) | 27.9 (25.7 to 28.7) | 11.0 (11.0 to 12.2) | 19.4 (17.3 to 20.9) | 9.5 (9.5 to 10.5) | 41.0 (40.6 to 42.8) | $0.0080\* |
| namespace | `nscloud-ubuntu-24.04-amd64-4x8` | 7.0 (6.0 to 7.0) | 3.4 (3.4 to 5.2) | 6,749 (6,741 to 6,863) | 25,230 (25,149 to 27,067) | 40,996 (40,701 to 42,307) | 4,366 (4,233 to 5,924) | 2,580 (2,380 to 4,436) | 662,024 (642,840 to 684,483) | 392,385 (377,979 to 518,156) | 56,677 (54,249 to 70,029) | **806 (691 to 924)** | 3.3 (2.9 to 3.5) | 4.0 (3.6 to 4.5) | 9.6 (9.6 to 9.7) | 5.6 (5.5 to 6.5) | 25.8 (22.8 to 25.8) | $0.0040 |
| runcloud | `runcloud-standard-4` | 10.0 (10.0 to 11.0) | 4.9 (4.5 to 5.4) | 6,239 (6,043 to 6,275) | 23,725 (22,123 to 24,009) | 42,776 (42,009 to 43,101) | 2,391 (1,871 to 5,859) | 950 (632 to 1,269) | 180,595 (165,259 to 205,417) | 162,014 (84,472 to 185,158) | 6,640 (6,449 to 6,766) | 83.4 (37.0 to 95.9) | 34.0 (20.3 to 57.7) | 67.5 (63.4 to 72.1) | 37.2 (30.9 to 45.6) | 23.1 (22.0 to 41.9) | 30.6 (29.5 to 31.6) | $0.0007 ($0.0007 to $0.0007) |
| runjob | `puzl-ubuntu-24.04` | 12.0 | 24.4 (22.2 to 24.7) | 1,224 (1,218 to 1,225) | 14,634 (14,579 to 14,679) | 15,544 (15,402 to 15,558) | 12,964 (11,371 to 14,224) | 4,313 (4,136 to 5,252) | 170,235 (115,944 to 180,325) | 147,568 (98,223 to 152,598) | 5,934 (5,065 to 6,098) | 46.1 (45.7 to 46.7) | 8.1 (7.5 to 10.6) | 22.1 (18.1 to 25.1) | 49.1 (47.6 to 58.3) | 20.2 (16.9 to 20.5) | 27.6 (27.4 to 27.7) | – |
| runloft | `runloft-ubuntu-24.04-4cpu` | 7.0 (6.0 to 7.0) | 8.3 (7.8 to 9.4) | 4,078 (4,051 to 4,124) | 15,969 (14,447 to 16,086) | 27,104 (24,881 to 27,150) | 1,243 (1,133 to 1,280) | 1,221 (1,103 to 1,484) | 53,079 (52,644 to 56,434) | 115,714 (108,946 to 119,783) | 3,403 (2,983 to 3,446) | 475 (445 to 477) | 8.9 (8.7 to 10.4) | 12.9 (10.3 to 13.1) | – | – | 47.2 (43.7 to 47.7) | $0.0048 ($0.0044 to $0.0048) |
| starsling | `starsling-ubuntu-24.04` | 7.0 | 9.1 (8.6 to 9.2) | 5,377 (5,179 to 5,507) | 27,088 (25,924 to 27,707) | 33,461 (32,493 to 33,835) | 11,912 (11,547 to 20,317) | 7,317 (5,121 to 11,742) | 205,502 (138,824 to 216,261) | 190,089 (189,899 to 192,172) | 23,251 (19,659 to 26,147) | 558 (537 to 629) | 3.0 (3.0 to 3.2) | 7.1 (6.2 to 7.9) | 24.2 (21.2 to 24.7) | 9.9 (9.1 to 10.6) | 23.3 (23.1 to 26.4) | $0.0032 ($0.0032 to $0.0036) |
| ubicloud | `ubicloud-standard-4` | 16.0 | 10.8 (8.4 to 11.1) | 5,855 (5,815 to 5,960) | 12,328 (12,327 to 12,558) | 41,536 (37,035 to 41,615) | 2,765 (2,520 to 3,296) | 1,214 (1,046 to 1,260) | 159,230 (157,819 to 160,755) | 123,405 (102,676 to 130,419) | 3,921 (2,282 to 5,266) | 205 (107 to 355) | 10.5 (9.3 to 10.6) | 14.8 (12.0 to 16.3) | 27.9 (26.4 to 28.6) | 10.1 (8.4 to 10.9) | 40.6 (38.3 to 43.8) | $0.0040 |
| warpbuild | `warp-ubuntu-2404-x64-4x` | 8.0 (8.0 to 9.0) | 8.3 (7.5 to 8.7) | 6,115 (5,946 to 6,201) | 12,749 (12,499 to 12,937) | 38,062 (37,340 to 38,274) | 3,966 (3,705 to 4,790) | 2,728 (2,484 to 3,638) | 27,665 (22,888 to 48,308) | 20,348 (17,502 to 34,939) | 1,955 (1,899 to 2,093) | 552 (472 to 583) | 4.8 (4.7 to 5.6) | 6.3 (5.9 to 7.0) | 20.5 (17.0 to 20.8) | 8.9 (7.5 to 11.4) | 38.5 (35.1 to 39.9) | $0.0080 |

\* Not plain pay-as-you-go, so the cost above leaves out:

- `depot-ubuntu-24.04-arm-4`: Needs a plan: Developer is $20 a month with 2,000 minutes included.
- `ubuntu-24.04-arm`: Free on public repos. This is GitHub's 4-core larger runner rate, which needs a GitHub Team ($4 per user a month) or Enterprise Cloud plan.
- `bitrise-runner-macos-26`: Needs a Build Hub plan: Basic is $15 a month and its compute budget is drawn down at this rate.
- `depot-macos-26`: Needs a plan: Developer is $20 a month with 2,000 minutes included.
- `bitrise-runner-linux-x64`: Needs a Build Hub plan: Basic is $15 a month and its compute budget is drawn down at this rate.
- `boat`: Needs a plan from $20 a month, which comes back as VM time. Job starts above the plan's included number cost $0.03-0.07 each.
- `buildkite-linux-amd64-4x16`: 4 vCPU hosted agents need the Pro plan, $30 per active user a month.
- `depot-ubuntu-24.04-4`: Needs a plan: Developer is $20 a month with 2,000 minutes included.
- `ubuntu-24.04`: Free on public repos. This is GitHub's 4-core larger runner rate, which needs a GitHub Team ($4 per user a month) or Enterprise Cloud plan.
- `homemade-small`: Pro is $20 a month and includes $20 of running time. Hobby is free with lower limits.
- `instabox-medium`: Pro is $20 a month and includes $20 of usage. The free plan runs one instabox-medium machine at a time.
- `monkci-ubuntu-24.04-4`: Needs a plan: Pro is $20 a month with 5,000 2-vCPU minutes included.

## Errors

- `groundbox-4vcpu` cache: cache-hit='', restored 0 bytes
- `boat` docker: the cached build didn't reuse the npm ci layer
- `boat` docker: the cached build didn't reuse the npm ci layer
- `boat` docker: the cached build didn't reuse the npm ci layer
- `homemade-small` docker: the cached build didn't reuse the npm ci layer
- `homemade-small` docker: the cached build didn't reuse the npm ci layer
- `bitrise-runner-linux-x64` docker: docker buildx build exited 1: ld /app/dist /usr/share/nginx/html
- `bitrise-runner-linux-x64` cache: cache-hit='', restored 0 bytes
- `bitrise-runner-linux-x64` docker: the cached build didn't reuse the npm ci layer
- `bitrise-runner-linux-x64` docker: docker buildx build exited 1: ld /app/dist /usr/share/nginx/html
