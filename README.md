# Awesome Infra [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> 收录计算机行业中各个领域的**基石类开源项目**（cornerstone / foundational projects）。

所谓"基石"，是指那些定义了一个领域、被无数上层软件所依赖、几乎成为事实标准的项目。就像 Chrome 之于浏览器、LLVM 之于编译器、QEMU 之于虚拟机、Linux 之于操作系统。

## 收录标准

一个项目要被收录，需要尽量满足以下条件：

- **开源**：必须是开源项目（这是硬性要求）。
- **基石地位**：是所在领域的事实标准，或大量上层项目直接构建于其上。
- **不可替代性**：很难找到功能与影响力相当的替代品，或替代品本身也脱胎于它。
- **广泛依赖**：被大量的商业产品、开源项目或基础设施所使用。
- **持续演进**：项目仍在活跃维护，或其代码/设计仍在被广泛沿用。

> 说明：本列表关注"关键基础设施"。以引擎、内核、运行时、协议实现、编译器等底层组件为主；同时也收录少量本身已成为事实标准、被生态广泛依赖的平台与工具（如 Kubernetes、Ansible），即便它们更接近成品。判断依据不是"是否底层"，而是"是否成为所在领域不可替代的地基"。

## 目录

> 按计算机技术栈自底向上排列：从固件/引导、内核，到运行时与通用库，再到网络、数据、AI 与上层研发运维工具。

- [引导与系统初始化](#引导与系统初始化)
- [操作系统与内核](#操作系统与内核)
- [虚拟化与容器](#虚拟化与容器)
- [系统库与运行时基础](#系统库与运行时基础)
- [编译器与工具链](#编译器与工具链)
- [构建系统](#构建系统)
- [编程语言运行时](#编程语言运行时)
- [压缩与序列化](#压缩与序列化)
- [密码学与安全](#密码学与安全)
- [文本、国际化与排版](#文本国际化与排版)
- [科学计算与数值库](#科学计算与数值库)
- [多媒体与图形](#多媒体与图形)
- [GUI 与应用框架](#gui-与应用框架)
- [浏览器与 Web 引擎](#浏览器与-web-引擎)
- [网络与代理](#网络与代理)
- [分布式系统与协调](#分布式系统与协调)
- [消息与事件流](#消息与事件流)
- [数据库与存储](#数据库与存储)
- [大数据与计算引擎](#大数据与计算引擎)
- [人工智能与机器学习](#人工智能与机器学习)
- [地理信息 (GIS)](#地理信息-gis)
- [区块链](#区块链)
- [版本控制](#版本控制)
- [基础设施即代码与自动化](#基础设施即代码与自动化)
- [可观测性](#可观测性)

---

## 引导与系统初始化

- **[coreboot](https://review.coreboot.org/plugins/gitiles/coreboot)** — 开源固件/BIOS 替代方案的旗舰项目，Chromebook 等大量设备的底层固件基石。
- **[TianoCore / EDK II](https://github.com/tianocore/edk2)** — UEFI 的参考实现，几乎所有现代 UEFI 固件都基于它构建。
- **[SeaBIOS](https://github.com/coreboot/seabios)** — 开源的传统 x86 BIOS 实现，QEMU/KVM 与 coreboot 的默认 BIOS。
- **[OpenSBI](https://github.com/riscv-software-src/opensbi)** — RISC-V 的 SBI 固件参考实现，RISC-V 启动链与特权态接口的基石。
- **[ARM Trusted Firmware (TF-A)](https://github.com/ARM-software/arm-trusted-firmware)** — ARM 平台安全固件的参考实现，可信启动链的底层基座。
- **[OpenBMC](https://github.com/openbmc/openbmc)** — 服务器带外管理 (BMC) 的开源固件栈，数据中心硬件管理广泛采用。
- **[U-Boot](https://source.denx.de/u-boot/u-boot)** — 嵌入式设备引导加载程序的事实标准，负责初始化硬件并拉起操作系统内核。
- **[GRUB](https://git.savannah.gnu.org/cgit/grub.git)** — 主流 Linux/PC 平台的引导加载程序，多系统启动的事实标准。
- **[systemd](https://github.com/systemd/systemd)** — 主流 Linux 发行版的 init 系统与服务管理事实标准，用户态启动的基石。

## 操作系统与内核

- **[Linux](https://github.com/torvalds/linux)** — 事实上的服务器/云/移动/嵌入式操作系统内核，支撑了从超算到 Android 的绝大部分现代计算。
- **[Android (AOSP)](https://cs.android.com/android)** — 全球装机量最大的移动操作系统平台，几乎所有非苹果手机厂商的 ROM 均衍生于此开源基座。
- **[FreeBSD](https://github.com/freebsd/freebsd-src)** — 高质量的类 Unix 系统，其网络栈与代码被苹果 (Darwin)、游戏主机、大量网络设备广泛借用。
- **[seL4](https://github.com/seL4/seL4)** — 首个通过形式化验证的微内核，安全关键领域的基石。
- **[Zephyr](https://github.com/zephyrproject-rtos/zephyr)** — 面向资源受限设备的实时操作系统 (RTOS)，物联网领域的重要基座。
- **[FreeRTOS](https://github.com/FreeRTOS/FreeRTOS)** — 装机量最大的嵌入式实时操作系统内核之一，微控制器与物联网设备的事实标准。
- **[RT-Thread](https://github.com/RT-Thread/rt-thread)** — 组件丰富的开源物联网 RTOS，在国内嵌入式生态中应用广泛。
- **[eCos](https://ecos.sourceware.org/)** — 老牌可配置的嵌入式实时操作系统，深度定制场景的经典基座。
- **[OpenBSD](https://github.com/openbsd/src)** — 以安全著称的类 Unix 系统，OpenSSH、LibreSSL、pf 防火墙的发源地。
- **[NetBSD](https://github.com/NetBSD/src)** — 以极致可移植性著称的类 Unix 系统，被大量嵌入式与研究平台采用。
- **[illumos](https://github.com/illumos/illumos-gate)** — OpenSolaris 的开源后继，ZFS、DTrace 等技术的重要源头。

## 虚拟化与容器

- **[QEMU](https://gitlab.com/qemu-project/qemu)** — 通用的机器模拟器与虚拟化器，几乎所有虚拟化/仿真方案的底层基石。
- **[KVM](https://www.linux-kvm.org/)** — Linux 内核内建的虚拟化模块，云计算 IaaS 的核心。
- **[containerd](https://github.com/containerd/containerd)** — 工业级容器运行时，Docker 与 Kubernetes 的底层容器管理核心。
- **[runc](https://github.com/opencontainers/runc)** — 依据 OCI 规范运行容器的参考实现，几乎所有容器最终都由它拉起。
- **[Kubernetes](https://github.com/kubernetes/kubernetes)** — 容器编排的事实标准，云原生基础设施的操作系统。
- **[Xen](https://github.com/xen-project/xen)** — 老牌 Type-1 hypervisor，早期公有云（含 AWS EC2）的基石。
- **[VirtualBox](https://github.com/mirror/vbox)** — 使用最广泛的开源 Type-2 hypervisor，桌面跨平台虚拟化的事实标准。
- **[libvirt](https://gitlab.com/libvirt/libvirt)** — 管理 KVM/QEMU/Xen 等虚拟化的事实标准 API 与工具集。
- **[Firecracker](https://github.com/firecracker-microvm/firecracker)** — 轻量安全的 microVM，AWS Lambda/Fargate 等 Serverless 的底层基石。
- **[gVisor](https://github.com/google/gvisor)** — 以用户态内核实现的容器沙箱，强隔离容器运行时的代表。

## 系统库与运行时基础

- **[glibc](https://sourceware.org/git/glibc.git)** — GNU C 标准库，绝大多数 Linux 用户态程序链接的系统基石。
- **[musl](https://git.musl-libc.org/cgit/musl)** — 轻量、严格遵循标准的 C 库，Alpine Linux 与大量容器镜像的基础。
- **[Bionic](https://cs.android.com/android/platform/superproject/main/+/main:bionic/)** — Android 的 C 标准库，支撑整个 Android 用户态运行时。
- **[BusyBox](https://git.busybox.net/busybox)** — 将大量 Unix 工具集成于单一可执行文件，嵌入式系统与容器镜像的用户态基石。
- **[Boost](https://github.com/boostorg/boost)** — C++ 生态的准标准库集合，大量特性后来被纳入 C++ 标准。
- **[PCRE2](https://github.com/PCRE2Project/pcre2)** — 广泛使用的正则表达式库，被大量语言与工具内嵌为正则引擎。
- **[ncurses](https://github.com/mirror/ncurses)** — 终端文本界面的事实标准库，无数 CLI/TUI 程序的底层。
- **[GNU Readline](https://git.savannah.gnu.org/cgit/readline.git)** — 命令行编辑与历史功能的基础库，被 Bash 及各类 REPL 广泛使用。
- **[libuv](https://github.com/libuv/libuv)** — 跨平台异步 I/O 库，Node.js 等运行时的事件循环基石。

## 编译器与工具链

- **[LLVM](https://github.com/llvm/llvm-project)** — 模块化编译器基础设施，Clang、Rust、Swift、Julia 等无数语言的后端基石。
- **[GCC](https://gcc.gnu.org/)** — GNU 编译器套件，Linux 生态的传统构建基石。
- **[Binutils](https://www.gnu.org/software/binutils/)** — 汇编器、链接器 (ld) 等底层二进制工具集合。
- **[GDB](https://sourceware.org/git/binutils-gdb.git)** — GNU 调试器，Linux/Unix 生态代码调试的事实标准。
- **[GNU Bison](https://www.gnu.org/software/bison/)** — 广泛使用的语法分析器生成器 (parser generator)。
- **[Flex](https://github.com/westes/flex)** — 词法分析器生成器 (lexer)，与 Bison 搭配构建编译前端。

## 构建系统

- **[GNU Make](https://www.gnu.org/software/make/)** — 最基础、最广泛使用的构建自动化工具。
- **[CMake](https://github.com/Kitware/CMake)** — 跨平台构建系统的主流元构建工具。
- **[Ninja](https://github.com/ninja-build/ninja)** — 专注极速增量构建的底层构建工具，常作为 CMake/Meson 的后端。
- **[Bazel](https://github.com/bazelbuild/bazel)** — 大规模单体仓库构建的重要基础设施。
- **[Meson](https://github.com/mesonbuild/meson)** — 现代高速构建系统，GNOME、systemd、Mesa 等广泛采用。
- **[GNU Autotools (Autoconf)](https://www.gnu.org/software/autoconf/)** — 经典的 ./configure 构建配置系统，Unix 软件移植的传统基石。

## 编程语言运行时

- **[V8](https://github.com/v8/v8)** — 高性能 JavaScript/WASM 引擎，Chrome 与 Node.js 的心脏。
- **[CPython](https://github.com/python/cpython)** — Python 的参考实现，AI/数据科学生态的运行时基石。
- **[OpenJDK](https://github.com/openjdk/jdk)** — Java 的开源参考实现，企业级后端与 Android 工具链的基础。
- **[Go](https://github.com/golang/go)** — 云原生时代大量基础设施（Docker、Kubernetes、etcd）所用的语言与运行时。
- **[Rust](https://github.com/rust-lang/rust)** — 系统级安全编程语言，正逐步进入内核与关键基础设施。
- **[.NET Runtime](https://github.com/dotnet/runtime)** — 跨平台的 CLR 运行时与基础类库。
- **[Lua](https://github.com/lua/lua)** — 轻量高效的嵌入式脚本语言，被游戏引擎、Redis、Nginx (OpenResty)、Neovim 等广泛内嵌。
- **[Node.js](https://github.com/nodejs/node)** — 基于 V8 的服务端 JavaScript 运行时平台，现代 Web 后端与前端工具链的基座。
- **[PHP](https://github.com/php/php-src)** — 驱动海量 Web 站点的脚本语言运行时 (Zend Engine)。
- **[Ruby](https://github.com/ruby/ruby)** — 优雅的动态语言参考实现 (MRI)，Rails 生态的基础。
- **[Erlang/OTP](https://github.com/erlang/otp)** — 高并发容错的 BEAM 虚拟机与平台，电信系统与 Elixir 的基石。

## 压缩与序列化

- **[zlib](https://github.com/madler/zlib)** — 部署量最大的压缩库，DEFLATE/gzip 的事实标准实现。
- **[Zstandard](https://github.com/facebook/zstd)** — 高压缩比与高速度兼顾的现代压缩算法，正广泛取代传统方案。
- **[LZ4](https://github.com/lz4/lz4)** — 极致速度的无损压缩库，被数据库与文件系统广泛内嵌。
- **[Protocol Buffers](https://github.com/protocolbuffers/protobuf)** — 跨语言结构化数据序列化的事实标准，gRPC 的基础。
- **[Brotli](https://github.com/google/brotli)** — Google 的通用压缩算法，HTTP 内容压缩的现代标准。
- **[Snappy](https://github.com/google/snappy)** — 追求速度的压缩库，被众多数据库与大数据系统内嵌。
- **[Apache Thrift](https://github.com/apache/thrift)** — 跨语言的序列化与 RPC 框架。
- **[FlatBuffers](https://github.com/google/flatbuffers)** — 零拷贝序列化库，游戏与高性能场景广泛使用。

## 密码学与安全

- **[OpenSSL](https://github.com/openssl/openssl)** — 互联网上最广泛使用的 TLS/加密库，HTTPS 的基石。
- **[BoringSSL](https://github.com/google/boringssl)** — Google 维护的 OpenSSL 分支，用于 Chrome/Android。
- **[OpenSSH](https://github.com/openssh/openssh-portable)** — 安全远程登录的事实标准实现。
- **[GnuPG](https://github.com/gpg/gnupg)** — OpenPGP 的核心实现，软件签名与加密的基石。
- **[libsodium](https://github.com/jedisct1/libsodium)** — 现代易用的加密库，广泛用于应用层加密。
- **[Mbed TLS](https://github.com/Mbed-TLS/mbedtls)** — 面向嵌入式的轻量 TLS/加密库。
- **[LibreSSL](https://github.com/libressl/portable)** — OpenBSD 维护的 OpenSSL 分支，注重代码质量与安全。
- **[NSS](https://github.com/nss-dev/nss)** — Mozilla 的网络安全服务库，Firefox 等的 TLS/加密底层。

## 文本、国际化与排版

- **[ICU](https://github.com/unicode-org/icu)** — Unicode 与国际化组件的事实标准，被浏览器、操作系统、数据库、JVM 广泛依赖。
- **[FreeType](https://gitlab.freedesktop.org/freetype/freetype)** — 无处不在的字体光栅化引擎，被 Android、Linux、众多系统用于文字渲染。
- **[HarfBuzz](https://github.com/harfbuzz/harfbuzz)** — 事实标准的文本整形引擎，浏览器与操作系统排版的底层。
- **[TeX](https://tug.org/texlive/)** — 高质量学术排版的基石，LaTeX 等系统的底层引擎。
- **[fontconfig](https://gitlab.freedesktop.org/fontconfig/fontconfig)** — Linux 字体配置与匹配的事实标准。
- **[Pango](https://gitlab.gnome.org/GNOME/pango)** — 国际化文本布局与渲染库，GTK 的文字排版底层。

## 科学计算与数值库

- **[LAPACK](https://github.com/Reference-LAPACK/lapack)** — 线性代数运算的参考实现（含 BLAS 接口），几乎所有数值计算的底层。
- **[NumPy](https://github.com/numpy/numpy)** — Python 科学计算生态的数组与数值基石。
- **[Eigen](https://gitlab.com/libeigen/eigen)** — 广泛使用的 C++ 线性代数模板库，众多图形/机器人/AI 项目的依赖。
- **[OpenBLAS](https://github.com/OpenMathLib/OpenBLAS)** — 高度优化的开源 BLAS 实现，被 NumPy 等广泛用作后端。
- **[FFTW](https://github.com/FFTW/fftw3)** — 快速傅里叶变换的事实标准库。
- **[GMP](https://gmplib.org/)** — 任意精度算术库，被 GCC、密码学库等广泛依赖。
- **[SciPy](https://github.com/scipy/scipy)** — 基于 NumPy 的科学计算算法库。
- **[pandas](https://github.com/pandas-dev/pandas)** — Python 数据分析的事实标准，数据科学与工程处理的核心库。

## 多媒体与图形

- **[FFmpeg](https://github.com/FFmpeg/FFmpeg)** — 音视频处理的瑞士军刀，几乎所有多媒体软件的底层。
- **[Mesa 3D](https://gitlab.freedesktop.org/mesa/mesa)** — 开源 OpenGL/Vulkan 实现，Linux 图形栈的基石。
- **[Skia](https://github.com/google/skia)** — 2D 图形库，Chrome、Android、Flutter 的渲染底座。
- **[libjpeg-turbo](https://github.com/libjpeg-turbo/libjpeg-turbo)** — 无处不在的高性能 JPEG 编解码库。
- **[VLC / libVLC](https://code.videolan.org/videolan/vlc)** — 跨平台媒体播放框架，libVLC 被大量应用嵌入作为播放内核。
- **[X.Org Server](https://gitlab.freedesktop.org/xorg/xserver)** — 长期作为 Linux/Unix 图形显示服务器的事实标准。
- **[Wayland](https://gitlab.freedesktop.org/wayland/wayland)** — 新一代显示服务器协议，正逐步取代 X11 成为 Linux 桌面图形基座。
- **[OpenCV](https://github.com/opencv/opencv)** — 计算机视觉领域使用最广泛的基石库。
- **[libpng](https://github.com/pnggroup/libpng)** — PNG 图像的官方参考编解码库。
- **[x264](https://code.videolan.org/videolan/x264)** — 最广泛使用的开源 H.264 视频编码器。
- **[dav1d](https://code.videolan.org/videolan/dav1d)** — VideoLAN 的高性能 AV1 解码器，浏览器与播放器广泛采用。
- **[Cairo](https://gitlab.freedesktop.org/cairo/cairo)** — 2D 矢量图形库，GTK 等的绘图底层。
- **[PipeWire](https://gitlab.freedesktop.org/pipewire/pipewire)** — 新一代 Linux 音视频路由框架，正取代 PulseAudio/JACK。
- **[GStreamer](https://gitlab.freedesktop.org/gstreamer/gstreamer)** — 模块化多媒体处理管道框架，Linux 桌面/嵌入式音视频应用的底层基石。

## GUI 与应用框架

- **[Qt](https://github.com/qt/qtbase)** — 最主流的跨平台 C++ GUI 框架，桌面与嵌入式应用的基石。
- **[GTK](https://gitlab.gnome.org/GNOME/gtk)** — GNOME 与大量 Linux 桌面应用的底层 GUI 工具包。
- **[Electron](https://github.com/electron/electron)** — 以 Chromium + Node.js 构建跨平台桌面应用的事实标准框架。
- **[Flutter Engine](https://github.com/flutter/engine)** — 驱动 Flutter 跨端渲染的 C++ 引擎（基于 Skia/Impeller）。
- **[SDL](https://github.com/libsdl-org/SDL)** — 跨平台多媒体与输入抽象层，游戏与多媒体应用的基石。
- **[Dear ImGui](https://github.com/ocornut/imgui)** — 即时模式 GUI 库，游戏与工具类软件的调试/编辑界面标准。
- **[wxWidgets](https://github.com/wxWidgets/wxWidgets)** — 使用原生控件的跨平台 C++ GUI 框架。

## 浏览器与 Web 引擎

- **[Chromium](https://github.com/chromium/chromium)** — Chrome、Edge、Electron 等的开源基座，Web 平台的事实标准实现。
- **[WebKit](https://github.com/WebKit/WebKit)** — Safari 的渲染引擎，iOS 上所有浏览器的底层。
- **[Gecko / Firefox](https://github.com/mozilla/gecko-dev)** — 独立于 Chromium 的重要 Web 引擎，Web 标准多样性的守护者。

## 网络与代理

- **[Nginx](https://github.com/nginx/nginx)** — 高性能 Web 服务器/反向代理，现代 Web 流量入口的基石。
- **[Envoy](https://github.com/envoyproxy/envoy)** — 云原生服务网格的数据面基石。
- **[HAProxy](https://github.com/haproxy/haproxy)** — 高可靠的负载均衡与代理软件。
- **[curl](https://github.com/curl/curl)** — 无处不在的数据传输库/工具 (libcurl)，被数十亿设备使用。
- **[BIND](https://gitlab.isc.org/isc-projects/bind9)** — 最广泛部署的 DNS 服务器实现。
- **[DPDK](https://github.com/DPDK/dpdk)** — 用户态高性能数据包处理框架，NFV 与高速网络数据面的基石。
- **[gRPC](https://github.com/grpc/grpc)** — 跨语言高性能 RPC 框架的事实标准，云原生服务间通信的基座。
- **[Apache HTTP Server](https://github.com/apache/httpd)** — 历史上最具影响力的 Web 服务器，长期占据事实标准地位。
- **[WireGuard](https://git.zx2c4.com/wireguard-linux/)** — 简洁高效的现代 VPN 协议，已并入 Linux 内核。
- **[Open vSwitch](https://github.com/openvswitch/ovs)** — 软件定义网络 (SDN) 的多层虚拟交换机基石。
- **[nftables / netfilter](https://git.netfilter.org/nftables)** — Linux 内核包过滤与防火墙框架的现代接口，Linux 网络策略的地基。
- **[CoreDNS](https://github.com/coredns/coredns)** — 灵活可插拔的 DNS 服务器，Kubernetes 集群 DNS 的事实标准。

## 分布式系统与协调

- **[ZooKeeper](https://github.com/apache/zookeeper)** — 分布式协调服务的经典基石。
- **[Raft (etcd/raft)](https://github.com/etcd-io/raft)** — 被广泛复用的 Raft 共识算法实现库。

## 消息与事件流

- **[Apache Kafka](https://github.com/apache/kafka)** — 分布式事件流平台的事实标准。
- **[RabbitMQ](https://github.com/rabbitmq/rabbitmq-server)** — 广泛使用的消息代理，AMQP 的代表实现。
- **[NATS](https://github.com/nats-io/nats-server)** — 云原生高性能消息系统。
- **[ZeroMQ](https://github.com/zeromq/libzmq)** — 高性能异步消息库，众多分布式系统的通信底层。
- **[Apache Pulsar](https://github.com/apache/pulsar)** — 存算分离的云原生分布式消息与流平台。

## 数据库与存储

- **[SQLite](https://www.sqlite.org/src/)** — 部署量最大的数据库引擎，嵌入在浏览器、手机、无数应用之中。
- **[PostgreSQL](https://github.com/postgres/postgres)** — 功能最完整的开源关系型数据库，众多衍生数据库的基石。
- **[MySQL](https://github.com/mysql/mysql-server)** — 互联网时代最流行的关系型数据库之一。
- **[Redis](https://github.com/redis/redis)** — 内存数据结构存储的事实标准，缓存/队列/会话的基座。
- **[RocksDB](https://github.com/facebook/rocksdb)** — 高性能嵌入式 KV 存储引擎，被众多数据库作为底层存储层。
- **[etcd](https://github.com/etcd-io/etcd)** — 强一致的分布式 KV 存储，Kubernetes 的状态大脑。
- **[Ceph](https://github.com/ceph/ceph)** — 统一的分布式存储系统（对象/块/文件），私有云存储的基石。
- **[Apache Cassandra](https://github.com/apache/cassandra)** — 高可用、去中心化的宽列分布式数据库。
- **[ClickHouse](https://github.com/ClickHouse/ClickHouse)** — 高性能列式 OLAP 数据库，实时分析的主力。
- **[DuckDB](https://github.com/duckdb/duckdb)** — 嵌入式列式分析数据库，数据分析领域快速普及。

## 大数据与计算引擎

- **[Apache Hadoop](https://github.com/apache/hadoop)** — 开启大数据时代的分布式存储与计算框架 (HDFS/MapReduce)。
- **[Apache Spark](https://github.com/apache/spark)** — 通用分布式计算引擎，大数据处理的主力基石。
- **[Apache Arrow](https://github.com/apache/arrow)** — 列式内存格式标准，跨系统数据交换的基石。
- **[Apache Lucene](https://github.com/apache/lucene)** — 全文检索的核心库，Elasticsearch/Solr 的底层引擎。
- **[Apache Parquet](https://github.com/apache/parquet-format)** — 列式存储文件格式的事实标准。
- **[Apache Iceberg](https://github.com/apache/iceberg)** — 面向大规模分析的开放表格式，数据湖标准之一。
- **[Trino](https://github.com/trinodb/trino)** — 分布式 SQL 查询引擎（原 PrestoSQL），跨数据源分析。
- **[Apache Flink](https://github.com/apache/flink)** — 有状态流处理的事实标准引擎，与 Spark 并列的大数据计算基石。
- **[Apache Beam](https://github.com/apache/beam)** — 统一批处理与流处理的编程模型，可运行于 Flink、Spark 等多种引擎之上。

## 人工智能与机器学习

- **[PyTorch](https://github.com/pytorch/pytorch)** — 当前深度学习研究与生产的主流框架基石。
- **[TensorFlow](https://github.com/tensorflow/tensorflow)** — 工业级深度学习框架，推动了 ML 工程化。
- **[llama.cpp](https://github.com/ggml-org/llama.cpp)** — 本地/边缘端 LLM 推理的基石实现。
- **[ONNX](https://github.com/onnx/onnx)** — 开放的神经网络模型交换格式标准。
- **[scikit-learn](https://github.com/scikit-learn/scikit-learn)** — 经典机器学习算法库的事实标准。
- **[Hugging Face Transformers](https://github.com/huggingface/transformers)** — 预训练模型的事实标准库，NLP/多模态生态的枢纽。
- **[JAX](https://github.com/jax-ml/jax)** — 可组合的高性能数值计算与自动微分框架。
- **[XGBoost](https://github.com/dmlc/xgboost)** — 梯度提升树的标杆实现，结构化数据场景常用。
- **[Ray](https://github.com/ray-project/ray)** — 分布式计算框架，大规模机器学习训练/推理与并行任务调度的主流基石。

## 地理信息 (GIS)

- **[GDAL](https://github.com/OSGeo/gdal)** — 地理空间栅格与矢量数据的转换/处理库，几乎所有 GIS 软件的底层基石。
- **[PROJ](https://github.com/OSGeo/PROJ)** — 坐标参考系与投影变换的事实标准库，被 GDAL、PostGIS 等广泛依赖。
- **[PostGIS](https://github.com/postgis/postgis)** — PostgreSQL 的空间扩展，开源地理空间数据库的事实标准。
- **[GEOS](https://github.com/libgeos/geos)** — 几何运算引擎，PostGIS、Shapely 等的底层。

## 区块链

- **[Bitcoin Core](https://github.com/bitcoin/bitcoin)** — 比特币网络的参考实现，加密货币领域的原点基石。
- **[go-ethereum](https://github.com/ethereum/go-ethereum)** — 以太坊最主流的节点实现，智能合约生态的核心。
- **[Solidity](https://github.com/ethereum/solidity)** — 以太坊智能合约的主流编程语言。

## 版本控制

- **[Git](https://github.com/git/git)** — 分布式版本控制的事实标准，现代软件协作的基石。
- **[libgit2](https://github.com/libgit2/libgit2)** — 可移植的 Git 核心实现库，被 GitHub、各类 IDE 与工具广泛内嵌复用。
- **[Mercurial](https://repo.mercurial-scm.org/hg)** — 与 Git 并列的经典分布式版本控制系统，仍在大型代码库中使用。
- **[Subversion](https://github.com/apache/subversion)** — 集中式版本控制的代表，长期作为企业与开源项目的协作基石。

## 基础设施即代码与自动化

- **[Ansible](https://github.com/ansible/ansible)** — 无代理配置管理与自动化的主流基础设施。
- **[cloud-init](https://github.com/canonical/cloud-init)** — 云主机首次启动初始化的事实标准。
- **[Helm](https://github.com/helm/helm)** — Kubernetes 应用打包与部署的事实标准（包管理器）。

## 可观测性

- **[Prometheus](https://github.com/prometheus/prometheus)** — 云原生监控与告警的事实标准。
- **[Grafana](https://github.com/grafana/grafana)** — 可观测性数据可视化的主流平台。
- **[OpenTelemetry](https://github.com/open-telemetry/opentelemetry-specification)** — 遥测数据采集的统一标准。
- **[Jaeger](https://github.com/jaegertracing/jaeger)** — 云原生分布式追踪的主流实现。
- **[Fluentd](https://github.com/fluent/fluentd)** — 统一日志采集层的事实标准（含 Fluent Bit）。

---

## 贡献

欢迎提交 PR 补充遗漏的基石项目。提交前请确认：

1. 项目是**开源**的（附上仓库/源码链接）。
2. 一句话说明它为什么是所在领域的**基石**（谁依赖它、它定义了什么标准）。
3. 放入合适的分类，保持每条目一句话简介的风格。

## License

[![CC0](https://licensebuttons.net/p/zero/1.0/88x31.png)](https://creativecommons.org/publicdomain/zero/1.0/)

本作品采用 CC0 公有领域声明。
