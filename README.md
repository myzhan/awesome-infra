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

> 说明：本列表关注"地基"而非"应用"。因此更倾向收录引擎、内核、运行时、协议实现、编译器等底层组件，而非直接面向终端用户的成品应用。

## 目录

- [操作系统与内核](#操作系统与内核)
- [虚拟化与容器](#虚拟化与容器)
- [编译器与工具链](#编译器与工具链)
- [编程语言运行时](#编程语言运行时)
- [浏览器与 Web 引擎](#浏览器与-web-引擎)
- [数据库与存储](#数据库与存储)
- [网络与代理](#网络与代理)
- [分布式系统与协调](#分布式系统与协调)
- [消息与流处理](#消息与流处理)
- [大数据与计算引擎](#大数据与计算引擎)
- [人工智能与机器学习](#人工智能与机器学习)
- [多媒体与图形](#多媒体与图形)
- [密码学与安全](#密码学与安全)
- [版本控制与构建](#版本控制与构建)
- [可观测性](#可观测性)

---

## 操作系统与内核

- **[Linux](https://github.com/torvalds/linux)** — 事实上的服务器/云/移动/嵌入式操作系统内核，支撑了从超算到 Android 的绝大部分现代计算。
- **[FreeBSD](https://github.com/freebsd/freebsd-src)** — 高质量的类 Unix 系统，其网络栈与代码被苹果 (Darwin)、游戏主机、大量网络设备广泛借用。
- **[seL4](https://github.com/seL4/seL4)** — 首个通过形式化验证的微内核，安全关键领域的基石。
- **[Zephyr](https://github.com/zephyrproject-rtos/zephyr)** — 面向资源受限设备的实时操作系统 (RTOS)，物联网领域的重要基座。

## 虚拟化与容器

- **[QEMU](https://gitlab.com/qemu-project/qemu)** — 通用的机器模拟器与虚拟化器，几乎所有虚拟化/仿真方案的底层基石。
- **[KVM](https://www.linux-kvm.org/)** — Linux 内核内建的虚拟化模块，云计算 IaaS 的核心。
- **[containerd](https://github.com/containerd/containerd)** — 工业级容器运行时，Docker 与 Kubernetes 的底层容器管理核心。
- **[runc](https://github.com/opencontainers/runc)** — 依据 OCI 规范运行容器的参考实现，几乎所有容器最终都由它拉起。
- **[Kubernetes](https://github.com/kubernetes/kubernetes)** — 容器编排的事实标准，云原生基础设施的操作系统。
- **[Xen](https://github.com/xen-project/xen)** — 老牌 Type-1 hypervisor，早期公有云（含 AWS EC2）的基石。

## 编译器与工具链

- **[LLVM](https://github.com/llvm/llvm-project)** — 模块化编译器基础设施，Clang、Rust、Swift、Julia 等无数语言的后端基石。
- **[GCC](https://gcc.gnu.org/)** — GNU 编译器套件，Linux 生态的传统构建基石。
- **[Binutils](https://www.gnu.org/software/binutils/)** — 汇编器、链接器 (ld) 等底层二进制工具集合。
- **[GNU Make](https://www.gnu.org/software/make/)** — 最基础、最广泛使用的构建自动化工具。

## 编程语言运行时

- **[V8](https://github.com/v8/v8)** — 高性能 JavaScript/WASM 引擎，Chrome 与 Node.js 的心脏。
- **[CPython](https://github.com/python/cpython)** — Python 的参考实现，AI/数据科学生态的运行时基石。
- **[OpenJDK](https://github.com/openjdk/jdk)** — Java 的开源参考实现，企业级后端与 Android 工具链的基础。
- **[Go](https://github.com/golang/go)** — 云原生时代大量基础设施（Docker、Kubernetes、etcd）所用的语言与运行时。
- **[Rust](https://github.com/rust-lang/rust)** — 系统级安全编程语言，正逐步进入内核与关键基础设施。
- **[.NET Runtime](https://github.com/dotnet/runtime)** — 跨平台的 CLR 运行时与基础类库。

## 浏览器与 Web 引擎

- **[Chromium](https://github.com/chromium/chromium)** — Chrome、Edge、Electron 等的开源基座，Web 平台的事实标准实现。
- **[WebKit](https://github.com/WebKit/WebKit)** — Safari 的渲染引擎，iOS 上所有浏览器的底层。
- **[Gecko / Firefox](https://github.com/mozilla/gecko-dev)** — 独立于 Chromium 的重要 Web 引擎，Web 标准多样性的守护者。

## 数据库与存储

- **[SQLite](https://www.sqlite.org/src/)** — 部署量最大的数据库引擎，嵌入在浏览器、手机、无数应用之中。
- **[PostgreSQL](https://github.com/postgres/postgres)** — 功能最完整的开源关系型数据库，众多衍生数据库的基石。
- **[MySQL](https://github.com/mysql/mysql-server)** — 互联网时代最流行的关系型数据库之一。
- **[Redis](https://github.com/redis/redis)** — 内存数据结构存储的事实标准，缓存/队列/会话的基座。
- **[RocksDB](https://github.com/facebook/rocksdb)** — 高性能嵌入式 KV 存储引擎，被众多数据库作为底层存储层。
- **[etcd](https://github.com/etcd-io/etcd)** — 强一致的分布式 KV 存储，Kubernetes 的状态大脑。

## 网络与代理

- **[Nginx](https://github.com/nginx/nginx)** — 高性能 Web 服务器/反向代理，现代 Web 流量入口的基石。
- **[Envoy](https://github.com/envoyproxy/envoy)** — 云原生服务网格的数据面基石。
- **[HAProxy](https://github.com/haproxy/haproxy)** — 高可靠的负载均衡与代理软件。
- **[curl](https://github.com/curl/curl)** — 无处不在的数据传输库/工具 (libcurl)，被数十亿设备使用。
- **[BIND](https://gitlab.isc.org/isc-projects/bind9)** — 最广泛部署的 DNS 服务器实现。

## 分布式系统与协调

- **[ZooKeeper](https://github.com/apache/zookeeper)** — 分布式协调服务的经典基石。
- **[Consul](https://github.com/hashicorp/consul)** — 服务发现与配置的重要基础设施。
- **[Raft (etcd/raft)](https://github.com/etcd-io/raft)** — 被广泛复用的 Raft 共识算法实现库。

## 消息与流处理

- **[Apache Kafka](https://github.com/apache/kafka)** — 分布式事件流平台的事实标准。
- **[RabbitMQ](https://github.com/rabbitmq/rabbitmq-server)** — 广泛使用的消息代理，AMQP 的代表实现。
- **[NATS](https://github.com/nats-io/nats-server)** — 云原生高性能消息系统。

## 大数据与计算引擎

- **[Apache Hadoop](https://github.com/apache/hadoop)** — 开启大数据时代的分布式存储与计算框架 (HDFS/MapReduce)。
- **[Apache Spark](https://github.com/apache/spark)** — 通用分布式计算引擎，大数据处理的主力基石。
- **[Apache Arrow](https://github.com/apache/arrow)** — 列式内存格式标准，跨系统数据交换的基石。
- **[Apache Lucene](https://github.com/apache/lucene)** — 全文检索的核心库，Elasticsearch/Solr 的底层引擎。

## 人工智能与机器学习

- **[PyTorch](https://github.com/pytorch/pytorch)** — 当前深度学习研究与生产的主流框架基石。
- **[TensorFlow](https://github.com/tensorflow/tensorflow)** — 工业级深度学习框架，推动了 ML 工程化。
- **[llama.cpp](https://github.com/ggml-org/llama.cpp)** — 本地/边缘端 LLM 推理的基石实现。
- **[ONNX](https://github.com/onnx/onnx)** — 开放的神经网络模型交换格式标准。

## 多媒体与图形

- **[FFmpeg](https://github.com/FFmpeg/FFmpeg)** — 音视频处理的瑞士军刀，几乎所有多媒体软件的底层。
- **[Mesa 3D](https://gitlab.freedesktop.org/mesa/mesa)** — 开源 OpenGL/Vulkan 实现，Linux 图形栈的基石。
- **[Skia](https://github.com/google/skia)** — 2D 图形库，Chrome、Android、Flutter 的渲染底座。
- **[libjpeg-turbo](https://github.com/libjpeg-turbo/libjpeg-turbo)** — 无处不在的高性能 JPEG 编解码库。

## 密码学与安全

- **[OpenSSL](https://github.com/openssl/openssl)** — 互联网上最广泛使用的 TLS/加密库，HTTPS 的基石。
- **[BoringSSL](https://github.com/google/boringssl)** — Google 维护的 OpenSSL 分支，用于 Chrome/Android。
- **[OpenSSH](https://github.com/openssh/openssh-portable)** — 安全远程登录的事实标准实现。
- **[GnuPG](https://github.com/gpg/gnupg)** — OpenPGP 的核心实现，软件签名与加密的基石。

## 版本控制与构建

- **[Git](https://github.com/git/git)** — 分布式版本控制的事实标准，现代软件协作的基石。
- **[LLVM](https://github.com/llvm/llvm-project)** — （见"编译器与工具链"）也是构建工具链的重要一环。
- **[CMake](https://github.com/Kitware/CMake)** — 跨平台构建系统的主流元构建工具。
- **[Bazel](https://github.com/bazelbuild/bazel)** — 大规模单体仓库构建的重要基础设施。

## 可观测性

- **[Prometheus](https://github.com/prometheus/prometheus)** — 云原生监控与告警的事实标准。
- **[Grafana](https://github.com/grafana/grafana)** — 可观测性数据可视化的主流平台。
- **[OpenTelemetry](https://github.com/open-telemetry/opentelemetry-specification)** — 遥测数据采集的统一标准。

---

## 贡献

欢迎提交 PR 补充遗漏的基石项目。提交前请确认：

1. 项目是**开源**的（附上仓库/源码链接）。
2. 一句话说明它为什么是所在领域的**基石**（谁依赖它、它定义了什么标准）。
3. 放入合适的分类，保持每条目一句话简介的风格。

## License

[![CC0](https://licensebuttons.net/p/zero/1.0/88x31.png)](https://creativecommons.org/publicdomain/zero/1.0/)

本作品采用 CC0 公有领域声明。
