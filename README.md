<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/profile-banner-dark.svg" />
    <img src="assets/profile-banner-light.svg" width="100%" alt="Menghua · 梦华" />
  </picture>
</div>

<br />

Independent Android low-level developer & Windows utility maker focused on OPLUS/OnePlus charging control, Linux kernel modules, DTBO hardware tuning, and Qualcomm display/graphics pipelines.

独立 Android 底层模块与 Windows 桌面小工具作者，专注欧加 / 一加恒压快充控制、Linux 内核模块、DTBO 硬件调校与高通图形管线增强。

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/wing-divider-dark.svg" />
    <img src="assets/wing-divider-light.svg" width="100%" alt="" />
  </picture>
</p>

## Featured Projects

### Android Kernel & Power (OnePlus / OPLUS)

| Project | Description | Stack |
| --- | --- | --- |
| [**menghua-tempo**](https://github.com/Menghua-ovo/menghua-tempo) | All-in-one charging & system tuning module for OPLUS/OnePlus with 5-KMI `cvchg.ko`, pure-std Rust daemon, 5+20 WebUI & companion App (tailored for Ace 5 Pro; recommended daily driver) / 梦华萤律：欧加系恒压控充与系统调校主力模块（一加 Ace 5 Pro 深度定制，日常装这一个就够） | `Rust` `C (Kernel)` `Java` `WebUI` |
| [**ace5pro-dtbo-tweaker**](https://github.com/Menghua-ovo/ace5pro-dtbo-tweaker) | Offline on-device DTBO unlocker for Ace 5 Pro: 5A PPS, 7A UFCS, and dual-mode refresh-rate OC (ADFR ≤144 Hz / AD296 up to 218 Hz; advanced, optional) / 萤律 DTBO：一加 Ace 5 Pro 离线硬件破限工坊（进阶非必装，刷后严禁回锁 BL） | `Android` `DTBO` `Python` `Shell` |
| [**ace5pro-lz4kds-zram**](https://github.com/Menghua-ovo/ace5pro-lz4kds-zram) | Standalone pure-source KernelSU preinit LZ4KDS + SDDC ZRAM module for Ace 5 Pro (ColorOS 15–17 auto-routing; mutually exclusive with Menghua Tempo built-in) / Ace 5 Pro 独立纯开源 LZ4KDS 内存压缩模块（与梦华萤律内置方案二选一） | `C (Kernel)` `KernelSU` `Shell` `CI` |

### Tablet & Desktop Utilities

| Project | Description | Stack |
| --- | --- | --- |
| [**tb710fu-magicos10-gpp-enhance**](https://github.com/Menghua-ovo/tb710fu-magicos10-gpp-enhance) | Systemless Qualcomm G-FRC frame interpolation, GLES 3.2 SGSR upscaling, FP32 HDR & dual-path video VPP enhancement for Lenovo Xiaoxin Pad Pro GT (TB710FU / MagicOS 10) / 联想小新平板 Pro GT 原生超分、插帧与 HDR/VPP 增强模块 | `C / NDK` `GLES` `Java` `KernelSU` |
| [**lol-blue-essence-shop**](https://github.com/Menghua-ovo/lol-blue-essence-shop) | Portable Windows desktop helper for League of Legends CN Blue Essence Emporium batch shopping & loot-box opening via Daojucity + LCU / 英雄联盟国服蓝色精粹商店批量购买与盲盒一键开箱工具 | `Python` `PySide6` `LCU API` `Windows` |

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
