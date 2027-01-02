<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/profile-banner-dark.svg" />
    <img src="assets/profile-banner-light.svg" width="100%" alt="Menghua · 梦华" />
  </picture>

<p>
  <a href="https://github.com/Menghua-ovo/menghua-tempo/releases/latest"><img src="https://img.shields.io/github/v/release/Menghua-ovo/menghua-tempo?style=flat-square&logo=github&label=Menghua%20Tempo&color=0f9d8a&cacheSeconds=300" alt="Menghua Tempo Latest Release" /></a>
  <a href="https://github.com/Menghua-ovo?tab=repositories&sort=stargazers"><img src="https://img.shields.io/github/stars/Menghua-ovo?affiliations=OWNER&style=flat-square&logo=github&label=Stars&color=e3b341&cacheSeconds=300" alt="GitHub Stars" /></a>
  <a href="https://www.coolapk.com/u/2890594"><img src="https://img.shields.io/badge/Coolapk-%40%E4%BD%BF%E4%B8%80%E9%A2%97%E5%BF%83%E5%85%8D%E4%BA%8E%E5%93%80%E4%BC%A4_-11ab60?style=flat-square" alt="Coolapk @使一颗心免于哀伤_" /></a>
  <a href="https://qm.qq.com/q/8QIkbbEARG"><img src="https://img.shields.io/badge/Project%20MHT%20QQ-1139289736-12B7F5?style=flat-square&logo=qq&logoColor=white" alt="QQ Group: Project MHT (1139289736)" /></a>
</p>
</div>

Independent Android low-level developer & Windows utility maker focused on OPLUS/OnePlus charging control, Linux kernel modules, DTBO hardware tuning, and Qualcomm display/graphics pipelines.

独立 Android 底层模块与 Windows 桌面小工具作者，专注欧加 / 一加恒压快充控制、Linux 内核模块、DTBO 硬件调校与高通图形管线增强。

<p align="center">
  <img src="https://img.shields.io/badge/Rust-24292f?style=flat-square&logo=rust&logoColor=F74C00" alt="Rust" />
  <img src="https://img.shields.io/badge/C%20%2F%20Linux%20Kernel-24292f?style=flat-square&logo=linux&logoColor=FCC624" alt="C / Linux Kernel" />
  <img src="https://img.shields.io/badge/Android%20%2F%20Java-24292f?style=flat-square&logo=android&logoColor=3DDC84" alt="Android / Java" />
  <img src="https://img.shields.io/badge/Python-24292f?style=flat-square&logo=python&logoColor=3776AB" alt="Python" />
  <img src="https://img.shields.io/badge/KernelSU-24292f?style=flat-square&logo=gnu&logoColor=0f9d8a" alt="KernelSU" />
  <img src="https://img.shields.io/badge/WebUI-24292f?style=flat-square&logo=html5&logoColor=E34F26" alt="WebUI" />
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/wing-divider-dark.svg" />
    <img src="assets/wing-divider-light.svg" width="100%" alt="" />
  </picture>
</p>

## Featured Projects

### Android Kernel & Power (OnePlus / OPLUS)

<table width="100%">
  <thead>
    <tr>
      <th align="left" width="24%">Project</th>
      <th align="left" width="54%">Description</th>
      <th align="left" width="22%">Stack</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td valign="middle">
        <a href="https://github.com/Menghua-ovo/menghua-tempo"><strong>menghua-tempo</strong></a><br />
        <a href="https://github.com/Menghua-ovo/menghua-tempo/releases/latest"><img src="https://img.shields.io/github/v/release/Menghua-ovo/menghua-tempo?style=flat-square&label=&color=0f9d8a&cacheSeconds=300" alt="Release" /></a>
        <a href="https://github.com/Menghua-ovo/menghua-tempo/releases"><img src="https://img.shields.io/github/downloads/Menghua-ovo/menghua-tempo/total?style=flat-square&label=Downloads&color=2ea44f&cacheSeconds=300" alt="Downloads" /></a>
      </td>
      <td valign="middle">
        All-in-one charging &amp; system tuning module for OPLUS/OnePlus with 5-KMI <code>cvchg.ko</code>, pure-std Rust daemon, 5+20 WebUI &amp; companion App (tailored for Ace 5 Pro; recommended daily driver)<br />
        梦华萤律：欧加系恒压控充与系统调校主力模块（一加 Ace 5 Pro 深度定制，日常装这一个就够）
      </td>
      <td valign="middle">
        <img src="https://img.shields.io/badge/Rust-24292f?style=flat-square&logo=rust&logoColor=F74C00" alt="Rust" />
        <img src="https://img.shields.io/badge/C%20(Kernel)-24292f?style=flat-square&logo=linux&logoColor=FCC624" alt="C (Kernel)" />
        <img src="https://img.shields.io/badge/Java-24292f?style=flat-square&logo=openjdk&logoColor=ED8B00" alt="Java" />
        <img src="https://img.shields.io/badge/WebUI-24292f?style=flat-square&logo=html5&logoColor=E34F26" alt="WebUI" />
      </td>
    </tr>
  </tbody>
  <tbody>
    <tr>
      <td valign="middle">
        <a href="https://github.com/Menghua-ovo/ace5pro-dtbo-tweaker"><strong>ace5pro-dtbo-tweaker</strong></a><br />
        <a href="https://github.com/Menghua-ovo/ace5pro-dtbo-tweaker/releases/latest"><img src="https://img.shields.io/github/v/release/Menghua-ovo/ace5pro-dtbo-tweaker?style=flat-square&label=&color=3b82f6&cacheSeconds=300" alt="Release" /></a>
        <a href="https://github.com/Menghua-ovo/ace5pro-dtbo-tweaker/releases"><img src="https://img.shields.io/github/downloads/Menghua-ovo/ace5pro-dtbo-tweaker/total?style=flat-square&label=Downloads&color=2ea44f&cacheSeconds=300" alt="Downloads" /></a>
      </td>
      <td valign="middle">
        Offline on-device DTBO unlocker for Ace 5 Pro: 5A PPS, 7A UFCS, and dual-mode refresh-rate OC (ADFR ≤144 Hz / AD296 up to 218 Hz; advanced, optional)<br />
        萤律 DTBO：一加 Ace 5 Pro 离线硬件破限工坊（进阶非必装，刷后严禁回锁 BL）
      </td>
      <td valign="middle">
        <img src="https://img.shields.io/badge/Android-24292f?style=flat-square&logo=android&logoColor=3DDC84" alt="Android" />
        <img src="https://img.shields.io/badge/DTBO-24292f?style=flat-square&logo=qualcomm&logoColor=3253DC" alt="DTBO" />
        <img src="https://img.shields.io/badge/Python-24292f?style=flat-square&logo=python&logoColor=3776AB" alt="Python" />
        <img src="https://img.shields.io/badge/Shell-24292f?style=flat-square&logo=gnubash&logoColor=4EAA25" alt="Shell" />
      </td>
    </tr>
  </tbody>
  <tbody>
    <tr>
      <td valign="middle">
        <a href="https://github.com/Menghua-ovo/ace5pro-lz4kds-zram"><strong>ace5pro-lz4kds-zram</strong></a><br />
        <a href="https://github.com/Menghua-ovo/ace5pro-lz4kds-zram/releases/latest"><img src="https://img.shields.io/github/v/release/Menghua-ovo/ace5pro-lz4kds-zram?style=flat-square&label=&color=3b82f6&cacheSeconds=300" alt="Release" /></a>
        <a href="https://github.com/Menghua-ovo/ace5pro-lz4kds-zram/releases"><img src="https://img.shields.io/github/downloads/Menghua-ovo/ace5pro-lz4kds-zram/total?style=flat-square&label=Downloads&color=2ea44f&cacheSeconds=300" alt="Downloads" /></a>
      </td>
      <td valign="middle">
        Standalone pure-source KernelSU preinit LZ4KDS + SDDC ZRAM module for Ace 5 Pro (ColorOS 15–17 auto-routing; mutually exclusive with Menghua Tempo built-in)<br />
        Ace 5 Pro 独立纯开源 LZ4KDS 内存压缩模块（与梦华萤律内置方案二选一）
      </td>
      <td valign="middle">
        <img src="https://img.shields.io/badge/C%20(Kernel)-24292f?style=flat-square&logo=linux&logoColor=FCC624" alt="C (Kernel)" />
        <img src="https://img.shields.io/badge/KernelSU-24292f?style=flat-square&logo=gnu&logoColor=0f9d8a" alt="KernelSU" />
        <img src="https://img.shields.io/badge/Shell-24292f?style=flat-square&logo=gnubash&logoColor=4EAA25" alt="Shell" />
        <img src="https://img.shields.io/badge/CI-24292f?style=flat-square&logo=githubactions&logoColor=2088FF" alt="CI" />
      </td>
    </tr>
  </tbody>
</table>

### Tablet & Desktop Utilities

<table width="100%">
  <thead>
    <tr>
      <th align="left" width="24%">Project</th>
      <th align="left" width="54%">Description</th>
      <th align="left" width="22%">Stack</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td valign="middle">
        <a href="https://github.com/Menghua-ovo/tb710fu-magicos10-gpp-enhance"><strong>tb710fu-magicos10-gpp-enhance</strong></a><br />
        <a href="https://github.com/Menghua-ovo/tb710fu-magicos10-gpp-enhance/releases/latest"><img src="https://img.shields.io/github/v/release/Menghua-ovo/tb710fu-magicos10-gpp-enhance?style=flat-square&label=&color=3b82f6&cacheSeconds=300" alt="Release" /></a>
        <a href="https://github.com/Menghua-ovo/tb710fu-magicos10-gpp-enhance/releases"><img src="https://img.shields.io/github/downloads/Menghua-ovo/tb710fu-magicos10-gpp-enhance/total?style=flat-square&label=Downloads&color=2ea44f&cacheSeconds=300" alt="Downloads" /></a>
      </td>
      <td valign="middle">
        Systemless Qualcomm G-FRC frame interpolation, GLES 3.2 SGSR upscaling, FP32 HDR &amp; dual-path video VPP enhancement for Lenovo Xiaoxin Pad Pro GT (TB710FU / MagicOS 10)<br />
        联想小新平板 Pro GT 原生超分、插帧与 HDR/VPP 增强模块
      </td>
      <td valign="middle">
        <img src="https://img.shields.io/badge/C%20%2F%20NDK-24292f?style=flat-square&logo=c&logoColor=A8B9CC" alt="C / NDK" />
        <img src="https://img.shields.io/badge/GLES-24292f?style=flat-square&logo=opengl&logoColor=5586A4" alt="GLES" />
        <img src="https://img.shields.io/badge/Java-24292f?style=flat-square&logo=openjdk&logoColor=ED8B00" alt="Java" />
        <img src="https://img.shields.io/badge/KernelSU-24292f?style=flat-square&logo=gnu&logoColor=0f9d8a" alt="KernelSU" />
      </td>
    </tr>
  </tbody>
  <tbody>
    <tr>
      <td valign="middle">
        <a href="https://github.com/Menghua-ovo/lol-blue-essence-shop"><strong>lol-blue-essence-shop</strong></a><br />
        <a href="https://github.com/Menghua-ovo/lol-blue-essence-shop/releases/latest"><img src="https://img.shields.io/github/v/release/Menghua-ovo/lol-blue-essence-shop?style=flat-square&label=&color=3b82f6&cacheSeconds=300" alt="Release" /></a>
        <a href="https://github.com/Menghua-ovo/lol-blue-essence-shop/releases"><img src="https://img.shields.io/github/downloads/Menghua-ovo/lol-blue-essence-shop/total?style=flat-square&label=Downloads&color=2ea44f&cacheSeconds=300" alt="Downloads" /></a>
      </td>
      <td valign="middle">
        Portable Windows desktop helper for League of Legends CN Blue Essence Emporium batch shopping &amp; loot-box opening via Daojucity + LCU<br />
        英雄联盟国服蓝色精粹商店批量购买与盲盒一键开箱工具
      </td>
      <td valign="middle">
        <img src="https://img.shields.io/badge/Python-24292f?style=flat-square&logo=python&logoColor=3776AB" alt="Python" />
        <img src="https://img.shields.io/badge/PySide6-24292f?style=flat-square&logo=qt&logoColor=41CD52" alt="PySide6" />
        <img src="https://img.shields.io/badge/LCU%20API-24292f?style=flat-square&logo=riotgames&logoColor=EB0029" alt="LCU API" />
        <img src="https://img.shields.io/badge/Windows-24292f?style=flat-square&logo=windowsterminal&logoColor=4D90FE" alt="Windows" />
      </td>
    </tr>
  </tbody>
</table>

<details>
<summary><b>Archived & Research Projects (3)</b></summary>

- [**Ace5Pro-Touch-Module**](https://github.com/Menghua-ovo/Ace5Pro-Touch-Module) — Early standalone touch sampling rate module, merged into [**menghua-tempo**](https://github.com/Menghua-ovo/menghua-tempo) / 早期独立触控模块，功能已并入梦华萤律。
- [**ace5pro-dtbo-charging-tweaker**](https://github.com/Menghua-ovo/ace5pro-dtbo-charging-tweaker) — Early charging-only DTBO tweaker, superseded by [**ace5pro-dtbo-tweaker**](https://github.com/Menghua-ovo/ace5pro-dtbo-tweaker) / 早期仅充电 DTBO 工具，已由萤律 DTBO 接替。
- [**ace5pro-pps5a-ko**](https://github.com/Menghua-ovo/ace5pro-pps5a-ko) — Reversible 5A PPS kernel PoC archive; use [**menghua-tempo**](https://github.com/Menghua-ovo/menghua-tempo) for daily 55W PPS without modifying DTBO / 免改 DTBO 5A PPS 内核机理研究归档，日常请直接使用梦华萤律。

</details>

## Contact & Feedback

When opening an issue, please include your device model, OS/kernel build, module/app version, and steps to reproduce (for Menghua Tempo, attach the one-click redacted diagnostic bundle).

提 Issue 反馈请附机型与系统版本、模块与 App 版本及复现步骤（梦华萤律可在诊断页一键导出脱敏诊断包）。

[Coolapk · @使一颗心免于哀伤_](https://www.coolapk.com/u/2890594) · [QQ Group · Project MHT (1139289736)](https://qm.qq.com/q/8QIkbbEARG)

<div align="center">
<p>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/tempo-eco-badge-dark.svg" />
    <img src="assets/tempo-eco-badge-light.svg" height="28" alt="Menghua Tempo Ecosystem · 梦华萤律生态" />
  </picture>
</p>
</div>
