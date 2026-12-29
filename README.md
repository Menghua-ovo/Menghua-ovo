<div align="center">

<h1>Hi, I'm Menghua 👋</h1>

<p><b>Android Root 底层调优与开源工具作者：同时维护一加 Ace 5 Pro（PKR110）与联想小新平板 Pro GT（TB710FU）两条 Android 底层开源线，覆盖 DTBO、内核模块、高通 GPP/VPP 图形管线、Rust 主控与 WebUI，并附带 Windows 桌面效率工具。</b></p>

<p>
  <a href="https://github.com/Menghua-ovo?tab=followers">
    <img src="https://img.shields.io/github/followers/Menghua-ovo?style=flat-square&logo=github&label=Followers&color=24292f" alt="Followers" />
  </a>
  <a href="https://github.com/Menghua-ovo?tab=repositories">
    <img src="https://img.shields.io/github/stars/Menghua-ovo?affiliations=OWNER&style=flat-square&logo=github&label=Total%20Stars&color=e3b341" alt="Total Stars" />
  </a>
  <img src="https://img.shields.io/badge/Focus-OnePlus%20Ace%205%20Pro-eb0028?style=flat-square&logo=oneplus&logoColor=white" alt="OnePlus Ace 5 Pro" />
  <img src="https://img.shields.io/badge/Tablet-Lenovo%20TB710FU-e2231a?style=flat-square&logo=lenovo&logoColor=white" alt="Lenovo TB710FU" />
  <img src="https://img.shields.io/badge/Platform-Android%20Root%20%7C%20Windows-3ddc84?style=flat-square&logo=android&logoColor=white" alt="Platform" />
</p>

<p>
  <a href="https://www.coolapk.com/u/2890594">
    <img src="https://img.shields.io/badge/%E9%85%B7%E5%AE%89-%E4%B8%AA%E4%BA%BA%E4%B8%BB%E9%A1%B5-11ab60?style=flat-square" alt="酷安个人主页" />
  </a>
  <a href="https://qm.qq.com/q/8QIkbbEARG">
    <img src="https://img.shields.io/badge/Project%20MHT%20QQ%E7%BE%A4-1139289736-12B7F5?style=flat-square&logo=qq&logoColor=white" alt="QQ 群：Project MHT（1139289736）" />
  </a>
</p>

</div>

---

## 📱 一加 Ace 5 Pro（PKR110）专区

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>🧰 <a href="https://github.com/Menghua-ovo/ace5pro-menghua-tool">梦华 Ace 5 Pro 工具箱</a></h3>
      <p>
        <a href="https://github.com/Menghua-ovo/ace5pro-menghua-tool/releases/latest">
          <img src="https://img.shields.io/github/v/release/Menghua-ovo/ace5pro-menghua-tool?style=flat-square&label=Release&color=0969da" alt="Release" />
        </a>
        <a href="https://github.com/Menghua-ovo/ace5pro-menghua-tool/releases">
          <img src="https://img.shields.io/github/downloads/Menghua-ovo/ace5pro-menghua-tool/total?style=flat-square&label=Downloads&color=2ea44f" alt="Downloads" />
        </a>
        <a href="https://github.com/Menghua-ovo/ace5pro-menghua-tool/stargazers">
          <img src="https://img.shields.io/github/stars/Menghua-ovo/ace5pro-menghua-tool?style=flat-square&label=Stars&color=e3b341" alt="Stars" />
        </a>
      </p>
      <p><b>一站式主力入口（V3.2.0 · APK 壳 V2.5.0）</b>：纯 <code>std</code> Rust 静态主控 <code>menghua_core</code> + <code>cvchg.ko</code>（<code>ko_abi=10</code>），把充电、显示、内存、触控与诊断整合成单一模块。</p>
      <ul>
        <li><b>全链路控充</b>：UFCS / PPS / SuperVOOC 三协议闭环恒压与温控、免改 DTBO 5A PPS（Hook G 默认开启自动适配）、亮屏 8A 快充、自定义停充与 PLC 旁路让渡 + 临时充满 100%、夜间慢充调度、前台应用联动、本次协议互斥预设与过压三重保护</li>
        <li><b>显示与内存</b>：亮屏/解锁多级跳板恢复超频高刷（DTBO/KO OC 通吃）、解容、触控采样率、媒体音量、<b>单开关算法驱动一体化 ZRAM</b>（内置 C15–C17 双变体 <code>lz4kds</code> 自动选包，与独立仓 <code>rc=7</code> 自动让渡）</li>
        <li><b>界面与诊断</b>：五页分级 WebUI（19 个二级页 · MIUIX / Material 3 双风格 · 自定义壁纸与主题中心）、安装期分域冲突自动避让与体检二选一裁决、<code>action.sh</code> 管理器一键入口、可选 APK 外壳（快捷磁贴与插拔电实时通知）、<code>adv_info</code> 握手与链路阻抗采集、脱敏诊断包与 SHA-256 在线更新</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h3>⚡ <a href="https://github.com/Menghua-ovo/ace5pro-dtbo-tweaker">Ace 5 Pro DTBO Tweaker</a></h3>
      <p>
        <a href="https://github.com/Menghua-ovo/ace5pro-dtbo-tweaker/releases/latest">
          <img src="https://img.shields.io/github/v/release/Menghua-ovo/ace5pro-dtbo-tweaker?style=flat-square&label=Release&color=0969da" alt="Release" />
        </a>
        <a href="https://github.com/Menghua-ovo/ace5pro-dtbo-tweaker/releases">
          <img src="https://img.shields.io/github/downloads/Menghua-ovo/ace5pro-dtbo-tweaker/total?style=flat-square&label=Downloads&color=2ea44f" alt="Downloads" />
        </a>
        <a href="https://github.com/Menghua-ovo/ace5pro-dtbo-tweaker/stargazers">
          <img src="https://img.shields.io/github/stars/Menghua-ovo/ace5pro-dtbo-tweaker?style=flat-square&label=Stars&color=e3b341" alt="Stars" />
        </a>
      </p>
      <p><b>硬件级离线分区配套工具（v1.1.0）</b>：在手机本地直接生成并刷入修改版 DTBO，放开硬件上限，全程离线不联网。</p>
      <ul>
        <li><b>充电上限</b>：满血 5A PPS（约 55W）、公版 UFCS 7A（仅改 <code>third</code> 路径，不动官方 100W）、SuperVOOC 阶梯提速与 4 档策略</li>
        <li><b>刷新率超频</b>：30–200 Hz 自定义档位与 ADFR 自动补齐（141–144 Hz 为实用上限，配合主仓可息屏重亮自动恢复）</li>
        <li><b>防砖保护</b>：解锁态免禁 AVB、支持完整 OTA 包提取 <code>dtbo</code>、刷前自动备份与刷后 SHA-256 回读校验</li>
      </ul>
    </td>
  </tr>
</table>

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>🧠 <a href="https://github.com/Menghua-ovo/ace5pro-lz4kds-zram">Ace 5 Pro LZ4KDS ZRAM</a></h3>
      <p>
        <a href="https://github.com/Menghua-ovo/ace5pro-lz4kds-zram/releases/latest">
          <img src="https://img.shields.io/github/v/release/Menghua-ovo/ace5pro-lz4kds-zram?style=flat-square&label=Release&color=0969da" alt="Release" />
        </a>
        <a href="https://github.com/Menghua-ovo/ace5pro-lz4kds-zram/releases">
          <img src="https://img.shields.io/github/downloads/Menghua-ovo/ace5pro-lz4kds-zram/total?style=flat-square&label=Downloads&color=2ea44f" alt="Downloads" />
        </a>
        <a href="https://github.com/Menghua-ovo/ace5pro-lz4kds-zram/stargazers">
          <img src="https://img.shields.io/github/stars/Menghua-ovo/ace5pro-lz4kds-zram?style=flat-square&label=Stars&color=e3b341" alt="Stars" />
        </a>
      </p>
      <p><b>独立轻量内存压缩侧载仓（v1.1.0 · GPL-2.0）</b>：纯源码 CI 同树编译 ColorOS 15/16（<code>6.6.89</code>）与 ColorOS 17（<code>6.6.118</code>）双变体 + 七重 ELF/ABI/CRC 硬门禁的 PKR110 <code>LZ4KDS + SDDC</code> KernelSU <code>preinit</code> 模块。</p>
      <ul>
        <li><b>真机收益</b>：512 MiB 样本实测相比原厂 <code>lz4</code> 物理内存再省 <b>29.1%</b>，相比 <code>zstdn_o</code> 写入快 <b>+94%</b>、随机读延迟降 <b>-41.6%</b></li>
        <li><b>定位区分</b>：面向<b>只需独立 ZRAM 侧载、不装整套工具箱</b>的用户（C15–C17 全系官包按机内下游符号 CRC 自动路由）；与主仓内置单开关 <code>lz4kds</code> 自动互斥让渡（<code>rc=7</code>）不双加载</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h3>🔬 <a href="https://github.com/Menghua-ovo/ace5pro-pps5a-ko">Ace 5 Pro 5A PPS PoC</a></h3>
      <p>
        <img src="https://img.shields.io/badge/Status-Research%20Archive%20%C2%B7%20%E7%A0%94%E7%A9%B6%E5%BD%92%E6%A1%A3%E5%81%9C%E6%9B%B4-6e7681?style=flat-square" alt="Research Archive" />
        <a href="https://github.com/Menghua-ovo/ace5pro-pps5a-ko/stargazers">
          <img src="https://img.shields.io/github/stars/Menghua-ovo/ace5pro-pps5a-ko?style=flat-square&label=Stars&color=e3b341" alt="Stars" />
        </a>
      </p>
      <p><b>早期内核机理研究归档（停更 · v0.4）</b>：在原厂 3A DTBO、不刷机不持久化的前提下，以 2 个 kprobe + 25 项受控可逆写入验证免改 DTBO 解锁 5A PPS。</p>
      <ul>
        <li><b>归档说明</b>：已停止更新，仅作研究复盘与机理记录，不提供刷机包；日常免改 DTBO 5A PPS 请直接使用 <b>梦华 Ace 5 Pro 工具箱</b></li>
        <li><b>共存红线</b>：严禁与主仓 <code>cvchg.ko</code> 或上游 <code>op13-cvchg</code> 同时加载</li>
      </ul>
    </td>
  </tr>
</table>

### 🧭 Ace 5 Pro 推荐安装组合（选谁不踩坑）

- **日常省心 / 不改系统分区（推荐大多数用户）** → 单装 [**`ace5pro-menghua-tool`**](https://github.com/Menghua-ovo/ace5pro-menghua-tool)（`V3.2.0`）：默认开启免改 DTBO 5A PPS（Hook G 自动适配）并提供单开关内置 `lz4kds` ZRAM（C15–C17 双变体），不改任何系统分区，无需再装独立 ZRAM 模块。
- **满血 5A PPS + 公版 UFCS 7A + 高刷超频** → [**`ace5pro-dtbo-tweaker`**](https://github.com/Menghua-ovo/ace5pro-dtbo-tweaker) + [**`ace5pro-menghua-tool`**](https://github.com/Menghua-ovo/ace5pro-menghua-tool)：DTBO 解锁硬件上限，主仓接管闭环温控、三重过压保护与亮屏高刷自动恢复；**刷修改版 DTBO 后严禁回锁 BL**。
- **只要纯内存压缩，不需要整套工具箱** → 单装 [**`ace5pro-lz4kds-zram`**](https://github.com/Menghua-ovo/ace5pro-lz4kds-zram)（`v1.1.0`）：支持 KernelSU + ColorOS 15 / 16（`6.6.89`）与 ColorOS 17（`6.6.118`）全系官包自动选包；若日后再装主仓，主仓自动让渡（`rc=7`）不冲突。
- **学习免改 DTBO 5A PPS 内核机理** → 阅读 [**`ace5pro-pps5a-ko`**](https://github.com/Menghua-ovo/ace5pro-pps5a-ko)（研究归档 · 停更 `v0.4`）：仅作机理记录，不作日常使用，严禁与主仓 `cvchg.ko` 同时加载。

<details>
<summary><b>Ace 5 Pro 历史归档子仓（2 个，已停止更新 · 功能已合并 / 取代）</b></summary>

| 仓库 | 状态与版本 | 原项目简介与替代去向 |
| :--- | :--- | :--- |
| [`Ace5Pro-Touch-Module`](https://github.com/Menghua-ovo/Ace5Pro-Touch-Module) | **历史归档**（停更 · `V1.1.1`） | 早期独立触控采样率模块，全部功能已并入 [`ace5pro-menghua-tool`](https://github.com/Menghua-ovo/ace5pro-menghua-tool) |
| [`ace5pro-dtbo-charging-tweaker`](https://github.com/Menghua-ovo/ace5pro-dtbo-charging-tweaker) | **历史归档**（停更 · `v1.0.0`） | 早期仅充电 DTBO 修改工具，已由 [`ace5pro-dtbo-tweaker`](https://github.com/Menghua-ovo/ace5pro-dtbo-tweaker) 取代 |

</details>

---

## 📟 联想小新平板 Pro GT（TB710FU）专区

<table>
  <tr>
    <td width="100%" valign="top">
      <h3>🎮 <a href="https://github.com/Menghua-ovo/tb710fu-magicos10-gpp-enhance">TB710FU MagicOS 10 高通原生超分插帧与 HDR / VPP 增强</a></h3>
      <p>
        <a href="https://github.com/Menghua-ovo/tb710fu-magicos10-gpp-enhance/releases/latest">
          <img src="https://img.shields.io/github/v/release/Menghua-ovo/tb710fu-magicos10-gpp-enhance?style=flat-square&label=Release&color=0969da" alt="Release" />
        </a>
        <a href="https://github.com/Menghua-ovo/tb710fu-magicos10-gpp-enhance/releases">
          <img src="https://img.shields.io/github/downloads/Menghua-ovo/tb710fu-magicos10-gpp-enhance/total?style=flat-square&label=Downloads&color=2ea44f" alt="Downloads" />
        </a>
        <a href="https://github.com/Menghua-ovo/tb710fu-magicos10-gpp-enhance/stargazers">
          <img src="https://img.shields.io/github/stars/Menghua-ovo/tb710fu-magicos10-gpp-enhance?style=flat-square&label=Stars&color=e3b341" alt="Stars" />
        </a>
        <img src="https://img.shields.io/badge/SoC-SM8650Q%20(pineapple)-3253dc?style=flat-square" alt="SM8650Q" />
        <img src="https://img.shields.io/badge/ROM-MagicOS%2010%20Port-fa782d?style=flat-square" alt="MagicOS 10" />
        <img src="https://img.shields.io/badge/SELinux-Enforcing-2ea44f?style=flat-square" alt="SELinux Enforcing" />
      </p>
      <p>专为<b>联想小新平板 Pro GT（TB710FU / SM8650Q，移植 MagicOS 10）</b>打造的纯内存系统级画质与帧率增强模块。</p>
      <ul>
        <li><b>游戏超分与硬件插帧</b>：零游戏进程注入，纯内存唤醒 SM8650Q Hexagon HTP v75 原生 G-FRC（<code>1×/2×/3×/4×</code> 实时热切）+ 自研 29 KB 单 Pass GLES 3.2 SGSR v1 超分（最高 3200×2000，内置 <code>gppservice</code> teardown 死锁护航）</li>
        <li><b>感知 HDR 与原生侧边栏</b>：全链路 FP32 单 Pass 感知 HDR（6 档预设 + 50/50 实时分屏），荣耀游戏管家原生嵌入「帧画」独立页（零遮挡、原厂灰黑橙白视觉，内置 <code>DexLocator</code> 抗升级）</li>
        <li><b>视频原生 VPP 双链路</b>：Java <code>MediaCodec</code> + 纯 C ARM64 NDK <code>AMediaCodec</code>（打通 PiliPlus <code>libmpv</code> 与荣耀视频），支持 AIS 2× AI 超分 + CVP FRC 光流补帧并发与倍速自动旁路</li>
        <li><b>安全与体验</b>：零改分区、零 <code>persist.*</code>、SELinux <code>Enforcing</code>、纯内存自挂载零弹窗，附带 KSU WebUI（甜点预设一键套用 + 10 项一键深度体检自愈）与三枚控制中心快捷磁贴</li>
      </ul>
    </td>
  </tr>
</table>

> [!TIP]
> **适用环境**：联想小新平板 Pro GT（`TB710FU` / `SM8650Q`）移植 MagicOS 10 + KernelSU + LSPosed（LSPosed 仅作用于荣耀游戏管家与视频应用，**绝不勾选任何游戏**）。

---

## 🖥️ PC 桌面开源工具

<table>
  <tr>
    <td width="100%" valign="top">
      <h3>🛒 <a href="https://github.com/Menghua-ovo/lol-blue-essence-shop">精粹商店助手（LOL Blue Essence Shop Helper）</a></h3>
      <p>
        <a href="https://github.com/Menghua-ovo/lol-blue-essence-shop/releases/latest">
          <img src="https://img.shields.io/github/v/release/Menghua-ovo/lol-blue-essence-shop?style=flat-square&label=Release&color=0969da" alt="Release" />
        </a>
        <a href="https://github.com/Menghua-ovo/lol-blue-essence-shop/releases">
          <img src="https://img.shields.io/github/downloads/Menghua-ovo/lol-blue-essence-shop/total?style=flat-square&label=Downloads&color=2ea44f" alt="Downloads" />
        </a>
        <a href="https://github.com/Menghua-ovo/lol-blue-essence-shop/stargazers">
          <img src="https://img.shields.io/github/stars/Menghua-ovo/lol-blue-essence-shop?style=flat-square&label=Stars&color=e3b341" alt="Stars" />
        </a>
        <img src="https://img.shields.io/badge/OS-Windows%2010%2F11%20x64-0078D6?style=flat-square&logo=windows&logoColor=white" alt="Windows" />
        <img src="https://img.shields.io/badge/UI-PySide6%20(MIUIX)-41CD52?style=flat-square&logo=qt&logoColor=white" alt="PySide6" />
        <a href="https://github.com/Menghua-ovo/lol-blue-essence-shop/blob/main/LICENSE">
          <img src="https://img.shields.io/github/license/Menghua-ovo/lol-blue-essence-shop?style=flat-square&label=License&color=6e7681" alt="License" />
        </a>
      </p>
      <p><b>英雄联盟国服「蓝色精粹商店」批量购买与盲盒开箱桌面工具</b>：纯绿色解压即用（ZIP 约 28.5 MB，免 Python / .NET / WebView2），不注入游戏进程、不改内存。</p>
      <ul>
        <li><b>道聚城 + LCU 双通道（实测覆盖 1842 项）</b>：道聚城 Web 主通道覆盖客户端看不到的 13 款神秘 Q 版图标、守卫、头衔并支持免原皮肤购买精粹价炫彩；LCU 客户端补齐 1463 款客户端精粹价炫彩、英雄、永恒星碑与双源已拥有联判</li>
        <li><b>免手动抓 Cookie + 安全结算</b>：内置系统浏览器扫码自动读取登录态与角色绑定；支持按余额全选、购物车差额核对与二次确认、道聚城限流退避重试，以及不乱杀客户端的 90s 冷却安全保底重连</li>
        <li><b>战利品盲盒一键开箱</b>：购入神秘 Q 版图标宝箱后支持一键调用 <code>/lol-loot/v1/recipes</code> 批量开启，告别手动逐个点开</li>
        <li><b>高效筛选与本地原画预览</b>：支持按英雄/分类/皮肤/价格四维度分组、价格档筛选、主配色色块与客户端本地炫彩立绘大图预览</li>
      </ul>
    </td>
  </tr>
</table>

---

## 🔬 近期开发动态

- **2026-12-30 · 梦华 Ace 5 Pro 工具箱 V3.2.0（APK V2.5.0）**：重构五页分级 WebUI 与 19 个二级页、自定义壁纸与主题中心、ZRAM 单开关算法驱动一体化（内置 C15–C17 双变体 `lz4kds`）、默认开启免 DTBO 55W PPS 与亮屏 8A、安装期分域冲突自动避让 + 闭源二进制深扫与体检二选一裁决、`action.sh` 管理器一键入口。
- **2026-12-29 · `ace5pro-lz4kds-zram` v1.1.0**：扩展 ColorOS 15 / 16（`6.6.89`）与 ColorOS 17（`6.6.118`）全系官包支持，CI 同树编译双 CRC 变体并按本机下游符号 CRC 自动选包。
- **2026-12-29 · TB710FU MagicOS 10 GPP/VPP 增强 v1.2.0**：新增 `gppservice` teardown 死锁护航、全链路 FP32 感知 HDR（6 档标定预设 + 50/50 实时分屏）、荣耀游戏管家原生「帧画」独立页、Java + NDK 双链路视频 VPP 并发增强与 WebUI 10 项一键深度体检自愈。
- **2026-12-29 · 梦华 Ace 5 Pro 工具箱 V3.1.0**：首次内置零侵入 `lz4kds` 侧载、自定义停充 + PLC 旁路让渡 + 临时充满 100%、夜间慢充调度、前台应用联动、本次协议互斥预设与 `adv_info` 握手阻抗诊断。
- **2026-12-28 · `ace5pro-lz4kds-zram` v1.0.0**：独立 GPL-2.0 纯源码 CI 侧载仓首发，通过 PKR110 七重 ELF/ABI/CRC 硬门禁与 512 MiB 真机基准验收。
- **2026-12-28 · 梦华 Ace 5 Pro 工具箱 V3.0.1**：内核模块升级 `ko_abi=10`（同步上游 `v2.5.0` 七钩子与双金丝雀）、亮屏/解锁多级阶梯跳板恢复高刷与全站自绘 `mx-sheet`。
- **2026-12-22 · DTBO Tweaker v1.1.0**：防砖加固（刷前机型与分区校验、刷后回读 SHA-256）、OTA `payload.bin` 提取与体积瘦身。
- **2026-12-11 · 精粹商店助手 v2.8.5**：修复误杀客户端、优化双源列表去重。

---

## 🛠️ 技术栈与常用工具

<p>
  <img src="https://img.shields.io/badge/Android-3DDC84?style=flat-square&logo=android&logoColor=white" alt="Android" />
  <img src="https://img.shields.io/badge/Linux%20Kernel-FCC624?style=flat-square&logo=linux&logoColor=black" alt="Linux Kernel" />
  <img src="https://img.shields.io/badge/C-A8B9CC?style=flat-square&logo=c&logoColor=black" alt="C" />
  <img src="https://img.shields.io/badge/C%2B%2B-00599C?style=flat-square&logo=cplusplus&logoColor=white" alt="C++" />
  <img src="https://img.shields.io/badge/Rust-000000?style=flat-square&logo=rust&logoColor=white" alt="Rust" />
  <img src="https://img.shields.io/badge/Shell%20(mksh)-4EAA25?style=flat-square&logo=gnubash&logoColor=white" alt="Shell (mksh)" />
  <img src="https://img.shields.io/badge/Java-007396?style=flat-square&logo=openjdk&logoColor=white" alt="Java" />
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/Qt%20(PySide6)-41CD52?style=flat-square&logo=qt&logoColor=white" alt="Qt PySide6" />
  <img src="https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black" alt="JavaScript" />
  <img src="https://img.shields.io/badge/Bun-000000?style=flat-square&logo=bun&logoColor=white" alt="Bun" />
  <img src="https://img.shields.io/badge/GitHub%20Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white" alt="GitHub Actions" />
</p>

---

<div align="center">
  <sub>使用过程中如遇问题，请前往对应仓库提交 Issue 并附带系统版本与导出日志。</sub>
  <br />
  <sub>开源交流群：QQ 群 <a href="https://qm.qq.com/q/8QIkbbEARG"><b>Project MHT</b></a>（群号 1139289736） · 酷安 <a href="https://www.coolapk.com/u/2890594"><b>@使一颗心免于哀伤_</b></a></sub>
</div>
