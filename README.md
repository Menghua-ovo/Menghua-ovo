<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/profile-banner-dark.svg" />
    <img src="assets/profile-banner-light.svg" width="100%" alt="梦华 · Menghua-ovo" />
  </picture>

  <p>
    <a href="https://github.com/Menghua-ovo?tab=followers">
      <img src="https://img.shields.io/github/followers/Menghua-ovo?style=flat-square&logo=github&label=Followers&color=24292f" alt="Followers" />
    </a>
    <a href="https://github.com/Menghua-ovo?tab=repositories">
      <img src="https://img.shields.io/github/stars/Menghua-ovo?affiliations=OWNER&style=flat-square&logo=github&label=Total%20Stars&color=e3b341" alt="Total Stars" />
    </a>
    <a href="https://www.coolapk.com/u/2890594">
      <img src="https://img.shields.io/badge/%E9%85%B7%E5%AE%89-%E4%BD%BF%E4%B8%80%E9%A2%97%E5%BF%83%E5%85%8D%E4%BA%8E%E5%93%80%E4%BC%A4_-11ab60?style=flat-square" alt="酷安个人主页" />
    </a>
    <a href="https://qm.qq.com/q/8QIkbbEARG">
      <img src="https://img.shields.io/badge/Project%20MHT%20QQ%E7%BE%A4-1139289736-12B7F5?style=flat-square&logo=qq&logoColor=white" alt="QQ 群：Project MHT（1139289736）" />
    </a>
  </p>
</div>

我是梦华，写 Android 底层模块，也做 Windows 桌面小工具。手机充电变慢时，我想先看清到底是温度、电量还是哪张内核选票在起作用——这是我做 **梦华萤律** 的起点。

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/wing-divider-dark.svg" />
    <img src="assets/wing-divider-light.svg" width="100%" alt="" />
  </picture>
</p>

## 📱 手机端项目

<table>
  <tr>
    <td colspan="2" valign="top">
      <h3>🦋 <a href="https://github.com/Menghua-ovo/menghua-tempo">梦华萤律 · Menghua Tempo</a></h3>
      <p>
        <a href="https://github.com/Menghua-ovo/menghua-tempo/releases/latest">
          <img src="https://img.shields.io/github/v/release/Menghua-ovo/menghua-tempo?style=flat-square&label=Release&color=0969da" alt="Release" />
        </a>
        <a href="https://github.com/Menghua-ovo/menghua-tempo/releases">
          <img src="https://img.shields.io/github/downloads/Menghua-ovo/menghua-tempo/total?style=flat-square&label=Downloads&color=2ea44f" alt="Downloads" />
        </a>
        <a href="https://github.com/Menghua-ovo/menghua-tempo/stargazers">
          <img src="https://img.shields.io/github/stars/Menghua-ovo/menghua-tempo?style=flat-square&label=Stars&color=e3b341" alt="Stars" />
        </a>
        <img src="https://img.shields.io/badge/Recommend-%E6%97%A5%E5%B8%B8%E4%B8%BB%E5%8A%9B%E9%A6%96%E9%80%89-0d9488?style=flat-square" alt="日常主力首选" />
      </p>
      <p><b>欧加系（一加 / OPPO / 真我）充电管理与系统调校主力模块</b>（原「梦华 Ace 5 Pro 工具箱」全面升级，一加 Ace 5 Pro 旗舰深度定制）。纯 <code>std</code> Rust 静态主控 + 5-KMI 内核钩子，<b>日常使用装这一个就够</b>。</p>
      <ul>
        <li><b>全链路控充与透视</b>：UFCS / PPS / SuperVOOC 闭环恒压与温控、免改 DTBO 55W PPS、固定档 9V PD 提速、自定义停充与夜间慢充、前台应用联动、20 节点限流选票透视与真健康反推</li>
        <li><b>显示、触控与内存</b>：亮屏/解锁自动恢复超频高刷、触控采样率、媒体音量、防超级省电、通用 ZRAM（Ace 5 Pro 专属内置单开关 LZ4KDS + SDDC 侧载与跨版本自愈）</li>
        <li><b>双端原生体验</b>：5+20 页「萤律青」主题 WebUI，管理器刷入主模块后可在设置里一键安装配套 <b>「萤律」App</b>（2×2 零轮询小组件、长按快捷切档、下拉磁贴、插电进度通知与一键诊断分享）</li>
      </ul>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>⚡ <a href="https://github.com/Menghua-ovo/ace5pro-dtbo-tweaker">萤律 DTBO（Ace 5 Pro DTBO Tweaker）</a></h3>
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
      <p><b>一加 Ace 5 Pro 离线硬件破限工坊</b>：本地直改并刷入 DTBO 分区，进阶配套、日常非必装（刷后严禁回锁 BL）。</p>
      <ul>
        <li><b>充电硬件破限</b>：满血 5A PPS、公版 UFCS 7A、SuperVOOC 阶梯提速</li>
        <li><b>双模刷新率超频</b>：标准 ADFR（≤144 Hz 免守护）与超限 AD296（最高真物理 218 Hz），支持 OTA 直提与免禁 AVB</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h3>🧠 <a href="https://github.com/Menghua-ovo/ace5pro-lz4kds-zram">Ace 5 Pro 独立 ZRAM 模块（LZ4KDS）</a></h3>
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
      <p><b>一加 Ace 5 Pro 独立纯开源 ZRAM 侧载</b>：面向只想单独使用 LZ4KDS 内存压缩、不装整套主力模块的用户。</p>
      <ul>
        <li><b>真机收益</b>：纯源码 CI 编译与七重 ELF/ABI/CRC 硬门禁，相比原厂 lz4 物理内存再省 29.1%、写入提速 94%</li>
        <li><b>全系兼容</b>：需原生 KernelSU preinit，覆盖 ColorOS 15–17 自动选包；与梦华萤律内置方案二选一自动让渡</li>
      </ul>
    </td>
  </tr>
</table>

<details>
<summary><b>旧项目去哪里了？（3 个历史 / 研究归档仓，已停止更新）</b></summary>

- [**Ace 5 Pro 早期独立触控模块**](https://github.com/Menghua-ovo/Ace5Pro-Touch-Module) — 全部功能已并入 [**梦华萤律**](https://github.com/Menghua-ovo/menghua-tempo)。
- [**早期仅充电 DTBO 工具**](https://github.com/Menghua-ovo/ace5pro-dtbo-charging-tweaker) — 已由新版 [**萤律 DTBO**](https://github.com/Menghua-ovo/ace5pro-dtbo-tweaker) 全面接替。
- [**5A PPS 免改 DTBO 早期验证项目**](https://github.com/Menghua-ovo/ace5pro-pps5a-ko) — 仅作驱动机理研究归档保留，日常免改分区用 55W PPS 请直接使用 [**梦华萤律**](https://github.com/Menghua-ovo/menghua-tempo)。

</details>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/wing-divider-dark.svg" />
    <img src="assets/wing-divider-light.svg" width="100%" alt="" />
  </picture>
</p>

## 🖥️ 平板与桌面项目

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>🎮 <a href="https://github.com/Menghua-ovo/tb710fu-magicos10-gpp-enhance">联想小新平板 Pro GT · 画面增强</a></h3>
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
      </p>
      <p>面向 <b>TB710FU（SM8650Q）MagicOS 10 移植环境</b> 的纯内存系统级画质与帧率增强模块，零改分区、SELinux Enforcing。</p>
      <ul>
        <li><b>游戏超分与插帧</b>：零游戏进程注入，唤醒高通原生 G-FRC 硬件插帧、单 Pass SGSR 超分与 FP32 感知 HDR，内嵌荣耀游戏管家「帧画」页</li>
        <li><b>视频 VPP 双链路</b>：Java + NDK 打通 AIS 2× AI 超分与 CVP 光流补帧，附带 KSU WebUI 一键深度体检与快捷磁贴</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h3>🛒 <a href="https://github.com/Menghua-ovo/lol-blue-essence-shop">精粹商店助手 · Windows</a></h3>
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
      </p>
      <p><b>英雄联盟国服蓝色精粹商店批量购买与盲盒开箱工具</b>（Windows 10/11 x64），纯绿色解压即用，不注入游戏、不改内存。</p>
      <ul>
        <li><b>道聚城 + LCU 双通道</b>：实测覆盖 1842 项商品（含神秘 Q 版图标、免原皮精粹炫彩与双源已拥有联判）</li>
        <li><b>扫码与一键开箱</b>：免手动抓 Cookie，支持按余额筛选、炫彩本地原画预览、差额核对结算与战利品盲盒批量开启</li>
      </ul>
    </td>
  </tr>
</table>

<br />

<div align="center">
  <p>
    <img src="https://img.shields.io/badge/Android-3DDC84?style=flat-square&logo=android&logoColor=white" alt="Android" />
    <img src="https://img.shields.io/badge/Linux%20Kernel-FCC624?style=flat-square&logo=linux&logoColor=black" alt="Linux Kernel" />
    <img src="https://img.shields.io/badge/C-A8B9CC?style=flat-square&logo=c&logoColor=black" alt="C" />
    <img src="https://img.shields.io/badge/Rust-000000?style=flat-square&logo=rust&logoColor=white" alt="Rust" />
    <img src="https://img.shields.io/badge/Shell%20(mksh)-4EAA25?style=flat-square&logo=gnubash&logoColor=white" alt="Shell (mksh)" />
    <img src="https://img.shields.io/badge/Java-007396?style=flat-square&logo=openjdk&logoColor=white" alt="Java" />
    <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python" />
    <img src="https://img.shields.io/badge/Qt%20(PySide6)-41CD52?style=flat-square&logo=qt&logoColor=white" alt="Qt PySide6" />
    <img src="https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black" alt="JavaScript" />
    <img src="https://img.shields.io/badge/GitHub%20Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white" alt="GitHub Actions" />
  </p>
  <sub>提 Issue 反馈请附上机型与系统版本、模块与 App 版本、复现步骤（梦华萤律可在诊断页一键导出脱敏诊断包）。</sub>
  <br />
  <sub><a href="https://www.coolapk.com/u/2890594"><b>酷安 · @使一颗心免于哀伤_</b></a> · <a href="https://qm.qq.com/q/8QIkbbEARG"><b>Project MHT 开源交流群（1139289736）</b></a></sub>
</div>
