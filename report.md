# Runner benchmark report

Benchmark version 6. 111 samples from 2 workflow run(s). Benchmark values are medians across samples, with the lowest to highest sample in brackets; the best median in each column is bold.

## Runners

| Provider | Label | CPU | vCPUs | Memory (GiB) | Disk (GB) | Virtualization | Location | Network | Samples |
|---|---|---|---|---|---|---|---|---|---|
| avrea | `avrea-ubuntu-24.04-arm-4-vcpu` | - | 4 | 14.7 | 155 | vm-other | Helsinki, FI | AS209378 Inios Oy | 3 |
| blacksmith | `blacksmith-4vcpu-ubuntu-2404-arm` | Ampere-1a | 4 | 11.7 | 133 | – | Phoenix, US | AS20454 SECURED SERVERS LLC | 3 |
| depot | `depot-ubuntu-24.04-arm-4` | Neoverse-V2 | 4 | 15.6 | 156 | qemu | Ashburn, US | AS14618 Amazon.com, Inc. | 3 |
| flamewill | `flamewill-4vcpu-16gb-ubuntu-2404` | Neoverse-V1<br>Neoverse-V2 | 4 | 15.3 | 190 | – | Columbus, US | AS16509 Amazon.com, Inc. | 3 |
| github | `ubuntu-24.04-arm` | Neoverse-N2 | 4 | 15.6 | 155 | microsoft | Des Moines, US | AS8075 Microsoft Corporation | 3 |
| ubicloud | `ubicloud-standard-4-arm` | Neoverse-N1 | 4 | 11.6 | 155 | – | Frankfurt am Main, DE | AS28753 Leaseweb Deutschland GmbH | 3 |
| warpbuild | `warp-ubuntu-2404-arm64-4x` | Neoverse-V2 | 4 | 15.3 | 155 | amazon | Ashburn, US | AS14618 Amazon.com, Inc. | 3 |
| avrea | `avrea-macos-26-8-vcpu` | Apple M5 Max (Virtual) | 8 | 24.0 | 361 | apple | Helsinki, FI | AS209378 Inios Oy | 3 |
| bitrise | `bitrise-runner-macos-26` | Apple M5 Pro (Virtual) | 9 | 27.0 | 302 | apple | Ashburn, US | AS36480 Bitrise | 3 |
| blacksmith | `blacksmith-6vcpu-macos-26` | Apple M5 Max (Virtual) | 6 | 24.0 | 439 | apple | San Jose, US | AS402960 MACWEB | 3 |
| depot | `depot-macos-26` | Apple M4 (Virtual) | 8 | 20.0 | 424 | apple | Ashburn, US | AS14618 Amazon.com, Inc. | 3 |
| github | `macos-26` | Apple M1 (Virtual) | 3 | 7.0 | 343 | apple | San Jose, US | AS8075 Microsoft Corporation | 3 |
| groundbox | `groundbox-macos` | Apple M6 (Virtual) | 12 | 12.0 | 139 | apple | Martinez, US | AS7922 Comcast Cable Communications, LLC | 3 |
| luxor | `luxor-macos-26-small` | Apple M4 Pro (Virtual) | 4 | 8.0 | 449 | apple | Seattle, US | AS19538 Luxor | 3 |
| warpbuild | `warp-macos-26-arm64-6x` | Apple M5 Pro (Virtual) | 6 | 22.0 | 424 | apple | Las Vegas, US | AS395337 MacStadium, Inc. | 3 |
| archil | `archil-ubuntu-24.04-4cpu` | AMD EPYC | 4 | 15.6 | 1081 | kvm | Boardman, US | AS16509 Amazon.com, Inc. | 3 |
| avrea | `avrea-ubuntu-24.04-4-vcpu` | AMD EPYC 4585PX 16-Core Processor | 4 | 14.7 | 156 | kvm | Roubaix, FR | AS16276 OVH SAS | 3 |
| bitrise | `bitrise-runner-linux-x64` | AMD EPYC-Genoa Processor | 4 | 15.6 | 155 | kvm | Chicago, US | AS36480 Bitrise | 3 |
| blacksmith | `blacksmith-4vcpu-ubuntu-2404` | AMD EPYC | 4 | 15.4 | 161 | kvm | Phoenix, US | AS20454 SECURED SERVERS LLC | 3 |
| boat | `boat` | AMD EPYC 4585PX 16-Core Processor | 4 | 7.8 | 84 | kvm | Roubaix, FR | AS16276 OVH SAS | 3 |
| buildkite | `buildkite-linux-amd64-4x16` | AMD EPYC | 4 | 15.7 | 101 | kvm + container | Ashburn, US | AS401483 Namespace Labs | 3 |
| celesto | `celesto-large` | AMD EPYC-Milan Processor<br>Intel(R) Xeon(R) Platinum 8375C CPU @ 2.90GHz | 4 | 14.5 | 59 | kvm | Warrenton, US | AS16276 OVH SAS | 3 |
| checklane | `checklane-4vcpu-ubuntu-2404` | AMD Ryzen 9 9950X | 4 | 15.6 | 169 | kvm | London, GB | AS212027 PebbleHost Ltd | 3 |
| depot | `depot-ubuntu-24.04-4` | AMD EPYC 9R45 96-Core Processor | 4 | 15.6 | 156 | kvm | Ashburn, US | AS14618 Amazon.com, Inc. | 3 |
| github | `ubuntu-24.04` | AMD EPYC 9V74 80-Core Processor<br>Intel(R) Xeon(R) 6975P-C | 4 | 15.3 | 155 | amazon | Boardman, US | AS16509 Amazon.com, Inc. | 3 |
| groundbox | `groundbox-4vcpu` | AMD EPYC | 4 | 15.6 | 63 | kvm | Warrenton, US | AS16276 OVH SAS | 3 |
| homemade | `homemade-small` | AMD EPYC | 4 | 7.8 | 32 | kvm | Gravelines, FR | AS16276 OVH SAS | 3 |
| instabox | `instabox-medium` | AMD EPYC | 4 | 7.8 | 21 | kvm | Boardman, US | AS16509 Amazon.com, Inc. | 3 |
| luxor | `luxor-ubuntu-medium-4c-8g` | AMD Ryzen 9 9950X 16-Core Processor | 4 | 7.8 | 156 | kvm | Seattle, US | AS19538 Luxor | 3 |
| monkci | `monkci-ubuntu-24.04-4` | AMD EPYC 9B45 | 4 | 14.6 | 144 | google | North Charleston, US | AS396982 Google LLC | 3 |
| namespace | `nscloud-ubuntu-24.04-amd64-4x8` | AMD EPYC | 4 | 7.8 | 68 | kvm + container | Ashburn, US | AS401483 Namespace Labs | 3 |
| runcloud | `runcloud-standard-4` | AMD EPYC | 4 | 17.2 | 42 | – | Falkenstein, DE | AS24940 Hetzner Online GmbH | 3 |
| runjob | `puzl-ubuntu-24.04` | AMD EPYC 7502 32-Core Processor | 12 | 30.7 | 158 | kvm | Tallinn, EE | AS57063 GPU Computing OU | 3 |
| runloft | `runloft-ubuntu-24.04-4cpu` | AMD EPYC | 4 | 12.0 | 19 | – | Wheaton, US | AS13335 Cloudflare, Inc. | 3 |
| starsling | `starsling-ubuntu-24.04` | AMD EPYC 9655P 96-Core Processor | 5 | 15.1 | 541 | kvm | New York City, US | AS398465 Rackdog, LLC | 3 |
| ubicloud | `ubicloud-standard-4` | AMD EPYC 4565P 16-Core Processor<br>AMD Ryzen 9 7950X3D 16-Core Processor | 4 | 15.6 | 155 | kvm | Falkenstein, DE | AS24940 Hetzner Online GmbH | 3 |
| warpbuild | `warp-ubuntu-2404-x64-4x` | AMD Ryzen 9 9950X 16-Core Processor | 4 | 15.6 | 265 | kvm | Chicago, US | AS398418 WarpBuild | 3 |

## Benchmarks

| Provider | Label | Queue (s) | Package install (s) | CPU 1 thread (events/s) | CPU all threads (events/s) | Memory bandwidth (MiB/s) | Seq read (MB/s) | Seq write (MB/s) | 4k rand read (IOPS) | 4k rand write (IOPS) | fsync writes (/s) | Download (MB/s) | Cache save 1 GB (s) | Cache restore 1 GB (s) | Docker build, no cache (s) | Docker build, cached (s) | Redis build (s) | $ per Redis build |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| avrea | `avrea-ubuntu-24.04-arm-4-vcpu` | 14.0 | 4.2 (4.1 to 4.5) | **13,672 (13,449 to 13,800)** | **50,575 (50,006 to 50,697)** | 85,245 (82,633 to 86,886) | 32,726 (29,279 to 33,243) | **26,635 (26,019 to 27,596)** | 95,026 (82,577 to 98,426) | 114,283 (109,292 to 116,621) | 4,148 (3,150 to 4,342) | 334 (300 to 342) | 2.4 (2.4 to 2.4) | 2.4 (2.3 to 2.4) | 9.4 (8.9 to 9.6) | **3.5 (3.5 to 3.5)** | 19.3 (19.2 to 21.6) | $0.0080 ($0.0080 to $0.0088) |
| blacksmith | `blacksmith-4vcpu-ubuntu-2404-arm` | 12.0 (11.0 to 12.0) | 13.0 (12.1 to 19.6) | 928 (927 to 929) | 3,649 (3,636 to 3,651) | 56,140 (55,707 to 56,215) | 1,509 (1,485 to 1,660) | 750 (737 to 754) | 216,439 (202,080 to 217,617) | 90,166 (87,680 to 92,934) | 10,399 (9,059 to 11,612) | 133 (98.3 to 301) | 4.2 (3.8 to 4.3) | 5.5 (4.9 to 5.6) | 14.7 (14.3 to 14.7) | 8.0 (7.7 to 8.0) | 54.4 (54.1 to 55.5) | $0.0050 |
| depot | `depot-ubuntu-24.04-arm-4` | **3.0** | 4.3 (4.0 to 4.8) | 3,334 (3,334 to 3,338) | 13,176 (13,155 to 13,184) | 99,149 (88,824 to 102,792) | 9,837 (8,971 to 10,556) | 12,815 (12,733 to 12,822) | 308,600 (304,098 to 316,846) | 297,723 (296,736 to 305,495) | 73,422 (72,487 to 74,024) | 353 (348 to 426) | 4.0 (3.2 to 4.1) | 2.6 (2.5 to 2.8) | 13.5 (12.7 to 14.5) | 7.2 (6.6 to 7.2) | 38.5 (37.7 to 39.3) | $0.0078 ($0.0076 to $0.0080)\* |
| flamewill | `flamewill-4vcpu-16gb-ubuntu-2404` | 38.0 (37.0 to 41.0) | 14.3 (11.8 to 16.5) | 3,329 (3,015 to 3,333) | 13,282 (12,001 to 13,301) | 87,892 (80,958 to 105,856) | 472 (315 to 472) | 226 (151 to 226) | 67,092 (67,091 to 69,677) | 33,545 (33,545 to 33,876) | 20,504 (9,644 to 20,584) | 517 (375 to 544) | 6.1 (5.7 to 7.4) | 4.1 (4.1 to 5.2) | 8.7 (8.5 to 10.0) | 6.2 | 40.3 (39.8 to 53.5) | $0.0022 |
| github | `ubuntu-24.04-arm` | 6.0 | 13.7 (13.7 to 21.4) | 3,960 (3,958 to 3,960) | 15,757 (15,742 to 15,758) | 106,244 (103,998 to 108,727) | 414 (413 to 414) | 352 (350 to 353) | 19,578 (19,566 to 19,636) | 19,572 (19,567 to 19,589) | 4,310 (4,085 to 4,320) | 416 (396 to 483) | 4.6 (4.4 to 5.5) | 6.3 (5.9 to 6.5) | 48.7 (46.7 to 48.9) | 11.8 (11.5 to 13.9) | 45.6 (44.4 to 49.5) | $0.0080\* |
| ubicloud | `ubicloud-standard-4-arm` | 21.0 (21.0 to 22.0) | 22.2 (22.2 to 23.9) | 3,349 (3,329 to 3,351) | 13,229 (13,118 to 13,255) | 58,564 (56,617 to 59,230) | 996 (990 to 1,014) | 919 (909 to 957) | 95,347 (89,406 to 107,336) | 91,216 (81,460 to 96,498) | 3,470 (3,208 to 3,527) | 99.0 (93.7 to 133) | 11.5 (9.6 to 12.4) | 12.3 (11.9 to 12.3) | 34.4 (33.7 to 35.7) | 16.3 (15.7 to 16.9) | 74.9 (69.0 to 75.6) | $0.0050 |
| warpbuild | `warp-ubuntu-2404-arm64-4x` | 20.0 (19.0 to 21.0) | 20.5 (19.1 to 26.7) | 3,333 (3,330 to 3,333) | 13,276 (13,274 to 13,277) | 90,255 (88,775 to 105,426) | 315 (315 to 315) | 315 (315 to 315) | 4,197 (4,196 to 4,198) | 4,198 | 516 (516 to 567) | 496 (487 to 522) | 3.8 (3.7 to 10.4) | 4.7 (4.6 to 6.3) | 42.4 (41.3 to 43.2) | 8.8 (8.6 to 10.1) | 41.6 (39.7 to 45.2) | $0.0060 |
| avrea | `avrea-macos-26-8-vcpu` | 26.0 (25.0 to 35.0) | 4.1 (4.0 to 4.2) | – | – | 112,727 (112,292 to 116,031) | 17,868 (17,815 to 18,087) | 17,917 (17,583 to 17,934) | 102,357 (101,462 to 102,594) | 62,681 (62,535 to 63,186) | – | 130 (113 to 425) | 2.9 (2.8 to 3.0) | 2.9 (2.7 to 3.2) | – | – | 13.3 (13.1 to 13.6) | $0.0187 |
| bitrise | `bitrise-runner-macos-26` | 34.0 (32.0 to 34.0) | 11.1 (10.6 to 11.8) | – | – | 119,525 (118,220 to 192,336) | 10,533 (9,742 to 10,722) | 10,327 (9,338 to 11,175) | 70,126 (69,065 to 95,075) | 35,869 (34,765 to 51,407) | – | 520 (443 to 552) | 8.9 (8.1 to 9.7) | 5.5 (4.9 to 6.8) | – | – | 15.6 (13.3 to 16.1) | $0.0300\* |
| blacksmith | `blacksmith-6vcpu-macos-26` | 30.0 (29.0 to 36.0) | 2.6 (2.6 to 2.8) | – | – | **168,692 (146,837 to 175,158)** | 12,061 (10,675 to 12,086) | 9,425 (8,419 to 10,550) | 54,382 (51,977 to 54,968) | 24,602 (23,284 to 25,298) | – | 303 (150 to 419) | 2.9 (2.6 to 2.9) | 4.6 (4.1 to 4.8) | – | – | 16.0 (14.0 to 17.9) | $0.0800 |
| depot | `depot-macos-26` | 10.0 (8.0 to 10.0) | 4.8 (4.8 to 4.9) | – | – | 57,893 (56,088 to 62,235) | 2,580 (2,565 to 2,612) | 1,312 (1,309 to 1,327) | 44,963 (44,947 to 44,973) | 22,169 (22,131 to 22,233) | – | 365 (356 to 388) | 3.9 (3.9 to 3.9) | 3.1 (3.1 to 3.2) | – | – | 14.9 (14.8 to 15.0) | $0.0200\* |
| github | `macos-26` | 6.0 (5.0 to 6.0) | 12.4 (10.5 to 15.4) | – | – | 36,580 (28,942 to 38,302) | 5,102 (3,931 to 6,092) | 3,912 (3,463 to 4,289) | 31,804 (20,817 to 48,165) | 11,744 (11,211 to 17,603) | – | 134 (129 to 139) | 15.3 (14.8 to 15.5) | 27.1 (19.7 to 30.4) | – | – | 46.2 (44.2 to 67.7) | $0.0620 ($0.0620 to $0.1240) |
| groundbox | `groundbox-macos` | 21.0 (20.0 to 186) | 5.5 (5.4 to 5.7) | – | – | 98,902 (97,840 to 99,031) | 14,186 (14,137 to 14,313) | 12,140 (11,649 to 14,051) | 113,718 (112,995 to 114,185) | 62,886 (60,886 to 64,214) | – | 37.6 (33.8 to 62.8) | **1.2 (1.2 to 1.2)** | – | – | – | **12.3 (12.2 to 12.7)** | $0.0108 |
| luxor | `luxor-macos-26-small` | 27.0 (26.0 to 27.0) | 4.9 (4.7 to 5.1) | – | – | 107,173 (100,024 to 107,756) | 13,571 (13,550 to 16,967) | 11,901 (10,625 to 14,720) | 97,205 (95,917 to 131,728) | 59,602 (59,095 to 75,994) | – | 241 (94.4 to 243) | 4.0 (3.0 to 4.0) | 3.6 (3.1 to 4.6) | – | – | 19.5 (18.3 to 19.7) | $0.0267 ($0.0253 to $0.0267) |
| warpbuild | `warp-macos-26-arm64-6x` | 31.0 (27.0 to 32.0) | 4.3 (4.1 to 4.7) | – | – | 161,722 (148,991 to 166,212) | 7,143 (6,900 to 7,587) | 5,775 (4,210 to 6,297) | 14,658 (13,950 to 15,632) | 8,922 (8,668 to 8,973) | – | 416 (155 to 441) | 5.1 (0.9 to 5.5) | 20.2 (15.0 to 25.4) | – | – | 14.8 (14.4 to 15.2) | $0.0800 |
| archil | `archil-ubuntu-24.04-4cpu` | 7.0 (7.0 to 25.0) | – | – | – | – | – | – | – | – | – | 469 (453 to 536) | 6.0 (5.9 to 6.3) | 17.0 (16.4 to 18.3) | 30.4 (29.0 to 39.9) | 16.4 (13.8 to 17.1) | 26.7 (26.4 to 26.8) | $0.0090\* |
| avrea | `avrea-ubuntu-24.04-4-vcpu` | 8.0 (8.0 to 9.0) | 3.1 (3.0 to 3.1) | 6,778 (6,764 to 6,799) | 26,808 (26,643 to 26,863) | 21,313 (21,225 to 21,351) | 15,854 (15,509 to 18,098) | 10,191 (10,012 to 10,217) | 242,340 (105,913 to 295,226) | 101,391 (88,394 to 135,036) | 28,803 (26,771 to 30,052) | 355 (308 to 637) | 3.9 (3.8 to 4.0) | 2.3 (2.1 to 2.4) | 10.2 (9.9 to 11.3) | 4.2 (3.9 to 4.3) | 22.6 (22.5 to 22.8) | $0.0031 |
| bitrise | `bitrise-runner-linux-x64` | 38.0 (38.0 to 41.0) | 14.3 (14.1 to 15.2) | 4,829 (4,812 to 5,119) | 9,933 (9,883 to 10,666) | 31,020 (28,120 to 62,033) | **44,516 (42,821 to 45,665)** | 5,086 (5,013 to 5,102) | 188,294 (183,715 to 194,730) | 192,787 (190,912 to 196,905) | 6,488 (6,381 to 6,507) | 455 (434 to 461) | 6.8 (6.5 to 7.0) | 4.8 (4.7 to 5.0) | – | – | 46.6 (40.6 to 50.5) | $0.0125\* |
| blacksmith | `blacksmith-4vcpu-ubuntu-2404` | 10.0 | 11.8 (11.2 to 13.3) | 5,645 (5,253 to 5,875) | 21,549 (18,769 to 22,383) | 12,411 (11,687 to 16,821) | 3,956 (2,633 to 4,725) | 1,424 (1,104 to 1,841) | 394,199 (380,414 to 562,985) | 259,653 (243,538 to 357,034) | 25,111 (19,484 to 30,242) | 242 (172 to 382) | 3.3 (3.1 to 3.8) | 3.5 (3.4 to 4.4) | **7.5 (5.9 to 9.8)** | 4.5 (4.2 to 4.8) | 36.6 (32.0 to 42.6) | $0.0080 |
| boat | `boat` | 9.0 | 18.4 (17.9 to 19.9) | 5,659 (4,547 to 5,714) | 17,393 (15,902 to 17,740) | 6,569 (6,159 to 7,852) | 3,182 (2,568 to 5,991) | 1,569 (1,510 to 2,164) | 238,322 (225,122 to 273,587) | 41,100 (37,561 to 43,931) | 578 (485 to 615) | 281 (278 to 306) | 36.9 (36.5 to 48.1) | 13.3 (12.9 to 14.8) | 45.8 (41.9 to 46.8) | – | 52.6 (51.2 to 54.1) | $0.0005 ($0.0005 to $0.0005)\* |
| buildkite | `buildkite-linux-amd64-4x16` | 6.2 (5.7 to 6.2) | 3.3 (3.2 to 3.3) | 6,775 (6,763 to 6,846) | 25,652 (25,104 to 26,188) | 8,623 (7,790 to 8,891) | 4,364 (4,338 to 4,551) | 2,261 (2,188 to 2,599) | 606,320 (596,140 to 612,754) | 359,599 (344,401 to 429,934) | 56,682 (54,472 to 58,192) | **552 (473 to 611)** | 4.3 (4.2 to 5.3) | 5.2 (3.1 to 5.2) | – | – | 25.2 (24.3 to 25.2) | $0.0069 ($0.0067 to $0.0069)\* |
| celesto | `celesto-large` | 11.0 (11.0 to 14.0) | 3.1 (2.1 to 3.7) | 3,840 (2,806 to 4,334) | 14,534 (11,362 to 17,113) | 32,906 (20,547 to 61,590) | 12,275 (4,950 to 16,252) | 10,138 (4,828 to 12,711) | 64,922 (57,444 to 315,126) | 63,982 (52,855 to 232,676) | 3,633 (2,168 to 26,604) | 405 (391 to 453) | 6.7 (6.7 to 7.6) | 11.3 (5.1 to 15.0) | 40.6 (38.7 to 44.0) | 14.1 (13.9 to 14.3) | 47.0 (36.5 to 60.6) | **$0.0011 ($0.0008 to $0.0014)** |
| checklane | `checklane-4vcpu-ubuntu-2404` | 7.0 | 3.4 (3.3 to 3.4) | 6,898 (6,885 to 6,976) | 26,708 (26,211 to 27,028) | 20,884 (19,193 to 21,472) | 26,837 (24,399 to 30,003) | 11,803 (9,360 to 12,753) | **715,177 (667,415 to 1,164,625)** | **746,292 (691,148 to 772,359)** | **182,358 (168,262 to 191,056)** | 304 (224 to 306) | 2.0 (2.0 to 2.2) | 2.6 (1.9 to 3.4) | 7.7 (7.4 to 8.2) | 4.6 (4.4 to 5.0) | 23.2 (23.1 to 23.3) | $0.0016 |
| depot | `depot-ubuntu-24.04-4` | **3.0 (3.0 to 11.0)** | 3.2 (3.2 to 3.3) | 5,332 (5,095 to 5,479) | 21,094 (20,410 to 21,506) | 33,425 (31,325 to 63,832) | 9,372 (9,117 to 10,398) | 12,491 (11,645 to 15,008) | 424,707 (403,945 to 498,885) | 406,541 (335,145 to 463,803) | 83,411 (57,002 to 92,772) | 421 (379 to 491) | 4.2 (3.9 to 4.7) | 2.6 (2.1 to 2.8) | 12.5 (11.6 to 12.6) | 8.9 (2.6 to 10.3) | 29.6 (25.9 to 30.7) | $0.0060 ($0.0052 to $0.0062)\* |
| github | `ubuntu-24.04` | 4.0 | 28.0 (22.6 to 31.0) | 3,299 (3,295 to 4,532) | 6,945 (6,924 to 9,534) | 27,024 (26,368 to 27,316) | 472 (403 to 472) | 226 (226 to 230) | 68,681 (17,998 to 69,070) | 33,545 (16,305 to 33,546) | 6,113 (1,986 to 8,404) | 285 (269 to 361) | 6.0 (5.5 to 9.4) | 14.2 (11.8 to 15.4) | 23.9 (21.3 to 24.6) | 14.2 (13.9 to 18.3) | 60.4 (59.3 to 64.8) | $0.0240 ($0.0120 to $0.0240)\* |
| groundbox | `groundbox-4vcpu` | 7.0 | 4.1 (4.1 to 4.4) | 6,832 (6,643 to 6,846) | 26,185 (26,089 to 26,967) | 10,906 (10,191 to 20,819) | 8,008 (6,382 to 8,300) | 2,233 (1,523 to 2,542) | 406,968 (262,289 to 407,468) | 314,174 (302,294 to 389,612) | 50,312 (49,461 to 54,535) | 58.9 (57.2 to 107) | 3.6 (2.2 to 3.6) | 2.6 (1.6 to 2.6) | 11.4 (10.9 to 11.4) | – | 29.0 (27.9 to 30.4) | $0.0030 ($0.0028 to $0.0031) |
| homemade | `homemade-small` | 7.0 | 12.3 (8.6 to 13.0) | 5,432 (5,423 to 5,493) | 20,631 (20,505 to 21,207) | 8,060 (8,021 to 15,680) | 3,928 (3,021 to 7,690) | 1,126 (1,090 to 1,674) | 268,832 (265,823 to 283,744) | 167,902 (165,622 to 218,907) | 28,772 (25,414 to 32,524) | 40.4 (36.4 to 59.2) | 5.3 (4.5 to 5.5) | 3.3 (3.0 to 3.7) | 17.6 (16.6 to 18.2) | 8.4 (8.3 to 9.0) | 32.4 (29.9 to 32.8) | $0.0003 ($0.0003 to $0.0003)\* |
| instabox | `instabox-medium` | 519 (225 to 817) | 8.0 (7.9 to 9.5) | 4,908 (4,804 to 5,021) | 19,497 (19,356 to 19,551) | 43,472 (33,511 to 45,723) | 4,053 (2,006 to 4,754) | 1,441 (909 to 1,788) | 207,197 (175,676 to 292,215) | 157,850 (135,907 to 265,250) | 3,245 (2,562 to 6,623) | 335 (97.0 to 338) | 70.4 (70.1 to 70.5) | 21.0 (20.5 to 21.1) | 29.1 (27.4 to 52.0) | 16.7 (15.5 to 18.3) | 34.2 (33.4 to 37.2) | $0.0003 ($0.0003 to $0.0004)\* |
| luxor | `luxor-ubuntu-medium-4c-8g` | 7.0 (7.0 to 8.0) | **2.6 (2.5 to 2.6)** | 6,844 (6,804 to 6,868) | 26,907 (26,687 to 26,933) | 21,409 (21,335 to 21,429) | 43,449 (42,500 to 43,638) | 19,095 (18,083 to 19,114) | 636,724 (614,746 to 640,355) | 557,736 (530,319 to 567,393) | 37,479 (33,729 to 39,874) | 374 (267 to 398) | 3.7 (3.4 to 3.9) | **1.6 (1.6 to 1.7)** | 11.4 (11.3 to 11.5) | 5.1 (4.9 to 5.2) | 23.2 (23.2 to 23.3) | $0.0032 |
| monkci | `monkci-ubuntu-24.04-4` | 10.0 | 9.5 (9.0 to 11.0) | 5,122 (5,111 to 5,129) | 10,695 (10,677 to 10,719) | 31,351 (29,999 to 31,555) | 367 (367 to 367) | 367 (367 to 367) | 3,830 (3,827 to 3,834) | 3,825 (3,825 to 3,826) | 780 (754 to 843) | 513 (208 to 515) | 27.5 (25.6 to 28.2) | 12.8 (11.1 to 12.8) | 18.1 (16.7 to 19.1) | 9.7 (8.5 to 9.9) | 40.8 (40.4 to 41.0) | $0.0080\* |
| namespace | `nscloud-ubuntu-24.04-amd64-4x8` | 12.0 | 3.6 (3.6 to 4.7) | 6,833 (6,721 to 6,853) | 26,210 (25,490 to 26,220) | 9,574 (8,813 to 10,477) | 4,443 (4,200 to 4,474) | 2,634 (2,424 to 2,900) | 627,833 (617,738 to 643,552) | 421,401 (405,456 to 446,359) | 54,322 (52,971 to 55,512) | 489 (466 to 568) | 4.1 (4.0 to 4.4) | 7.4 (4.7 to 7.8) | 11.2 (10.6 to 15.8) | 6.5 (5.4 to 7.0) | 24.8 (24.8 to 25.6) | $0.0040 |
| runcloud | `runcloud-standard-4` | 15.0 (13.0 to 15.0) | 7.2 (3.7 to 7.7) | 3,786 (3,766 to 6,318) | 15,013 (15,004 to 24,342) | 47,874 (28,634 to 48,249) | 1,558 (1,224 to 2,842) | 455 (364 to 481) | 113,967 (112,964 to 154,379) | 70,631 (66,568 to 163,921) | 3,049 (2,975 to 7,872) | 249 (65.2 to 653) | 25.7 (12.9 to 26.3) | 22.0 (18.6 to 54.2) | 45.6 (45.2 to 51.8) | 23.1 (21.9 to 26.8) | 47.6 (31.4 to 47.8) | $0.0011 ($0.0007 to $0.0011) |
| runjob | `puzl-ubuntu-24.04` | 15.0 (13.0 to 15.0) | 19.0 (14.9 to 19.8) | 1,221 (1,211 to 1,226) | 14,564 (14,564 to 14,667) | 68,345 (23,903 to 70,941) | 10,975 (7,476 to 13,992) | 5,764 (3,723 to 7,382) | 182,308 (109,694 to 213,752) | 155,415 (99,831 to 167,391) | 6,128 (4,900 to 6,409) | 48.9 (46.4 to 52.4) | 7.7 (1.5 to 7.8) | 38.7 (33.2 to 44.3) | 43.8 (41.6 to 58.6) | 21.2 (16.4 to 21.4) | 27.3 (27.1 to 27.4) | – |
| runloft | `runloft-ubuntu-24.04-4cpu` | 9.0 (9.0 to 10.0) | 8.2 (5.8 to 13.3) | 3,659 (3,585 to 4,160) | 14,173 (12,539 to 16,023) | 46,126 (44,934 to 65,091) | 822 (732 to 1,617) | 588 (546 to 1,033) | 85,803 (53,032 to 89,486) | 72,996 (67,124 to 126,461) | 1,340 (1,148 to 3,984) | 314 (245 to 349) | 9.8 (8.0 to 11.6) | 13.3 (11.5 to 15.7) | – | – | 59.8 (41.9 to 60.2) | $0.0060 ($0.0042 to $0.0061) |
| starsling | `starsling-ubuntu-24.04` | 8.0 (8.0 to 9.0) | 7.9 (7.3 to 8.7) | 5,597 (5,591 to 5,599) | 27,778 (27,106 to 27,909) | 68,746 (53,487 to 77,694) | 15,452 (13,438 to 21,617) | 8,784 (8,575 to 12,624) | 209,043 (185,715 to 223,135) | 192,481 (183,953 to 197,771) | 26,759 (22,994 to 31,006) | 541 (512 to 545) | 3.9 (3.2 to 4.5) | 8.5 (6.3 to 10.6) | 17.7 (17.1 to 17.9) | 11.8 (9.3 to 12.9) | 24.1 (23.3 to 36.8) | $0.0033 ($0.0032 to $0.0049) |
| ubicloud | `ubicloud-standard-4` | 17.0 (16.0 to 18.0) | 8.6 (8.2 to 10.3) | 5,873 (5,787 to 6,191) | 12,379 (12,255 to 13,203) | 16,833 (16,060 to 17,557) | 2,905 (2,868 to 3,360) | 2,713 (1,300 to 2,883) | 167,842 (155,590 to 176,448) | 152,574 (139,095 to 168,396) | 4,126 (4,003 to 6,025) | 167 (112 to 422) | 10.8 (8.4 to 12.1) | 13.2 (9.5 to 16.3) | 21.9 (20.6 to 23.6) | 9.2 (9.2 to 9.3) | 38.4 (35.6 to 39.3) | $0.0040 |
| warpbuild | `warp-ubuntu-2404-x64-4x` | 10.0 (9.0 to 10.0) | 8.5 (7.5 to 8.6) | 6,091 (6,075 to 6,220) | 12,732 (12,638 to 13,184) | 17,142 (13,034 to 20,023) | 3,820 (3,723 to 3,964) | 2,715 (2,695 to 3,344) | 41,242 (30,598 to 71,627) | 25,275 (24,426 to 40,193) | 2,136 (1,877 to 2,209) | 479 (428 to 526) | 4.9 (4.5 to 5.0) | 6.8 (6.2 to 6.9) | 21.7 (17.8 to 21.7) | 10.2 (8.8 to 14.6) | 36.5 (34.7 to 37.8) | $0.0080 |

\* Not plain pay-as-you-go, so the cost above leaves out:

- `depot-ubuntu-24.04-arm-4`: Needs a plan: Developer is $20 a month with 2,000 minutes included.
- `ubuntu-24.04-arm`: Free on public repos. This is GitHub's 4-core larger runner rate, which needs a GitHub Team ($4 per user a month) or Enterprise Cloud plan.
- `bitrise-runner-macos-26`: Needs a Build Hub plan: Basic is $15 a month and its compute budget is drawn down at this rate.
- `depot-macos-26`: Needs a plan: Developer is $20 a month with 2,000 minutes included.
- `archil-ubuntu-24.04-4cpu`: Needs the Developer plan, with a $10 monthly minimum that usage counts toward. Uploads such as cache saves cost $0.07 per GB.
- `bitrise-runner-linux-x64`: Needs a Build Hub plan: Basic is $15 a month and its compute budget is drawn down at this rate.
- `boat`: Needs a plan from $20 a month, which comes back as VM time. Job starts above the plan's included number cost $0.03-0.07 each.
- `buildkite-linux-amd64-4x16`: 4 vCPU hosted agents need the Pro plan, $30 per active user a month.
- `depot-ubuntu-24.04-4`: Needs a plan: Developer is $20 a month with 2,000 minutes included.
- `ubuntu-24.04`: Free on public repos. This is GitHub's 4-core larger runner rate, which needs a GitHub Team ($4 per user a month) or Enterprise Cloud plan.
- `homemade-small`: Pro is $20 a month and includes $20 of running time. Hobby is free with lower limits.
- `instabox-medium`: Pro is $20 a month and includes $20 of usage. The free plan runs one instabox-medium machine at a time.
- `monkci-ubuntu-24.04-4`: Needs a plan: Pro is $20 a month with 5,000 2-vCPU minutes included.

## Errors

- `groundbox-4vcpu` docker: the cached build didn't reuse the npm ci layer
- `groundbox-4vcpu` docker: the cached build didn't reuse the npm ci layer
- `groundbox-4vcpu` docker: the cached build didn't reuse the npm ci layer
- `puzl-ubuntu-24.04` cache: cache-hit='', restored 0 bytes
- `boat` docker: the cached build didn't reuse the npm ci layer
- `boat` docker: the cached build didn't reuse the npm ci layer
- `boat` docker: the cached build didn't reuse the npm ci layer
- `archil-ubuntu-24.04-4cpu` apt_install: ['sudo', 'env', 'DEBIAN_FRONTEND=noninteractive', 'apt-get', 'install', '-y', '-qq', 'sysbench', 'fio', 'build-essential'] exited 100: E: Failed to fetch http://archive.ubuntu.com/ubuntu/pool/universe/l/luajit2/libluajit2-5.1-2_2.1-20230410-1build1_amd64.deb  Connection failed [IP: 104.20.28.246 80]
- `archil-ubuntu-24.04-4cpu` cpu_single: [Errno 2] No such file or directory: 'sysbench'
- `archil-ubuntu-24.04-4cpu` cpu_multi: [Errno 2] No such file or directory: 'sysbench'
- `archil-ubuntu-24.04-4cpu` memory: [Errno 2] No such file or directory: 'sysbench'
- `archil-ubuntu-24.04-4cpu` disk: [Errno 2] No such file or directory: 'fio'
- `archil-ubuntu-24.04-4cpu` fsync: [Errno 2] No such file or directory: 'fio'
- `archil-ubuntu-24.04-4cpu` apt_install: ['sudo', 'env', 'DEBIAN_FRONTEND=noninteractive', 'apt-get', 'install', '-y', '-qq', 'sysbench', 'fio', 'build-essential'] exited 100: E: Failed to fetch http://archive.ubuntu.com/ubuntu/pool/universe/l/luajit2/libluajit2-5.1-common_2.1-20230410-1build1_all.deb  Connection failed [IP: 172.66.152.176 80]
- `archil-ubuntu-24.04-4cpu` cpu_single: [Errno 2] No such file or directory: 'sysbench'
- `archil-ubuntu-24.04-4cpu` cpu_multi: [Errno 2] No such file or directory: 'sysbench'
- `archil-ubuntu-24.04-4cpu` memory: [Errno 2] No such file or directory: 'sysbench'
- `archil-ubuntu-24.04-4cpu` disk: [Errno 2] No such file or directory: 'fio'
- `archil-ubuntu-24.04-4cpu` fsync: [Errno 2] No such file or directory: 'fio'
- `archil-ubuntu-24.04-4cpu` apt_install: ['sudo', 'env', 'DEBIAN_FRONTEND=noninteractive', 'apt-get', 'install', '-y', '-qq', 'sysbench', 'fio', 'build-essential'] exited 100: E: Failed to fetch http://archive.ubuntu.com/ubuntu/pool/universe/l/luajit2/libluajit2-5.1-2_2.1-20230410-1build1_amd64.deb  Connection failed [IP: 172.66.152.176 80]
- `archil-ubuntu-24.04-4cpu` cpu_single: [Errno 2] No such file or directory: 'sysbench'
- `archil-ubuntu-24.04-4cpu` cpu_multi: [Errno 2] No such file or directory: 'sysbench'
- `archil-ubuntu-24.04-4cpu` memory: [Errno 2] No such file or directory: 'sysbench'
- `archil-ubuntu-24.04-4cpu` disk: [Errno 2] No such file or directory: 'fio'
- `archil-ubuntu-24.04-4cpu` fsync: [Errno 2] No such file or directory: 'fio'
- `bitrise-runner-linux-x64` docker: docker buildx build exited 1: ld /app/dist /usr/share/nginx/html
- `bitrise-runner-linux-x64` docker: docker buildx build exited 1: #15 [stage-3 2/2] COPY --from=build /app/dist /usr/share/nginx/html
- `bitrise-runner-linux-x64` docker: docker buildx build exited 1: ld /app/dist /usr/share/nginx/html
- `starsling-ubuntu-24.04` cache: cache-hit='', restored 0 bytes
- `flamewill-4vcpu-16gb-ubuntu-2404` docker: the cached build didn't reuse the npm ci layer
- `flamewill-4vcpu-16gb-ubuntu-2404` docker: the cached build didn't reuse the npm ci layer
- `warp-macos-26-arm64-6x` cache: cache-hit='', restored 0 bytes
- `groundbox-macos` cache: cache-hit='', restored 0 bytes
- `groundbox-macos` cache: cache-hit='', restored 0 bytes
- `groundbox-macos` cache: cache-hit='', restored 0 bytes
