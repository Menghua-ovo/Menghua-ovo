<div align="center">

<h1>Hi, I'm Menghua 👋</h1>

<p><b>一加 Ace 5 Pro（PKR110）充电与系统调优工具作者：从 DTBO、内核钩子到 WebUI 的全链路改造。</b></p>

<p>
  <a href="https://github.com/Menghua-ovo?tab=followers">
    <img src="https://img.shields.io/github/followers/Menghua-ovo?style=flat-square&logo=github&label=Followers&color=24292f" alt="Followers" />
  </a>
  <a href="https://github.com/Menghua-ovo?tab=repositories">
    <img src="https://img.shields.io/github/stars/Menghua-ovo?affiliations=OWNER&style=flat-square&logo=github&label=Total%20Stars&color=e3b341" alt="Total Stars" />
  </a>
  <img src="https://img.shields.io/badge/Focus-OnePlus%20Ace%205%20Pro-eb0028?style=flat-square&logo=oneplus&logoColor=white" alt="Focus" />
  <img src="https://img.shields.io/badge/Platform-Android%20Root-3ddc84?style=flat-square&logo=android&logoColor=white" alt="Platform" />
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

## 📱 核心开源项目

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
      <p>一加 Ace 5 Pro 的 KernelSU / Magisk 模块：把充电、温控、显示、触控、音量、内存与界面整合进一个工具箱。</p>
      <ul>
        <li><b>充电控制</b>：UFCS / PPS / SuperVOOC 三协议协同恒压控充、免改 DTBO 5A PPS（Hook G 可选）、公版 UFCS 7A、亮屏快充、过压三重保护</li>
        <li><b>系统与显示</b>：解容、亮屏/解锁自动恢复超频刷新率、触控采样率、媒体音量、ZRAM（含第三方 <code>lz4kds</code> 友好共存）、2% 防超级省电</li>
        <li><b>核心</b>：纯 <code>std</code> Rust 静态主控 <code>menghua_core</code>，KO 按 KMI 自动匹配（<code>ko_abi=10</code> · 七钩子），异常 fail-closed 降级用户态</li>
        <li><b>体验</b>：四页 WebUI（双风格 · 自绘 <code>mx-sheet</code>）、可选 APK 外壳、SHA-256 校验的在线更新</li>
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
      <p>在手机上生成并刷入修改版 DTBO，解锁刷新率与充电上限，全程本地处理、不联网。</p>
      <ul>
        <li><b>刷新率超频</b>：30–200 Hz 自定义档位，141–144 Hz 为实用上限（视面板体质与实现方式而定）</li>
        <li><b>充电上限</b>：PPS 55W、UFCS 7A、SuperVOOC 提速，4 档策略可选</li>
        <li><b>防砖</b>：免禁 AVB、自动备份、刷后回读 SHA-256、A/B 槽位恢复</li>
      </ul>
    </td>
  </tr>
</table>

### 🧭 Ace 5 Pro 生态分工一览

| 仓库 | 角色定位 | 核心职责 |
| :--- | :--- | :--- |
| [`ace5pro-menghua-tool`](https://github.com/Menghua-ovo/ace5pro-menghua-tool) | **运行时主力模块** | Rust 主控 + `cvchg.ko`（`ko_abi=10`）：闭环恒压/温控、免改 DTBO 5A PPS（可选）、亮屏恢复高刷、解容、触控/ZRAM/WebUI |
| [`ace5pro-dtbo-tweaker`](https://github.com/Menghua-ovo/ace5pro-dtbo-tweaker) | **离线分区工具** | 修改 DTBO 放开硬件上限：5A PPS、公版 UFCS 7A、SuperVOOC 阶梯、30–200 Hz 刷新率档位，解锁态免禁 AVB |
| [`ace5pro-pps5a-ko`](https://github.com/Menghua-ovo/ace5pro-pps5a-ko) | **内核机理研究归档** | PKR110 原厂 3A DTBO 免改 DTBO 5A PPS 前期独立 25 项可逆写入 PoC 成果（因上游 `v2.5.0` 更新统一方案，为防兼容性分叉主力模块 `V3.0.1+` 沿用上游 Hook G） |

> [!TIP]
> **工具搭配建议**：公版 UFCS 7A 与屏幕刷新率超频档位仍需通过 `ace5pro-dtbo-tweaker` 刷入修改版 DTBO；**5A PPS 现同时支持「修改版 DTBO」与「免改 DTBO 内核 Hook G（`V3.0.1+` 默认关闭可选）」两条路线**。
> 只刷 DTBO 只有静态阈值，闭环温控、过压三重保护、2.8V 关机截止与亮屏自动恢复高刷需要搭配 `ace5pro-menghua-tool`。
> **刷入修改版 DTBO 后严禁回锁 Bootloader**，否则会因 AVB hash 校验失败变砖。

<details>
<summary><b>更多公开仓库与实验项目</b></summary>

| 仓库 | 简介 | 状态 |
| :--- | :--- | :--- |
| [`ace5pro-pps5a-ko`](https://github.com/Menghua-ovo/ace5pro-pps5a-ko) | Ace 5 Pro（PKR110）原厂 3A DTBO 免改 DTBO 5A PPS 受控可逆写入 PoC（GKI 6.6.118） | 研究归档 |
| [`lol-blue-essence-shop`](https://github.com/Menghua-ovo/lol-blue-essence-shop) | 英雄联盟国服蓝色精粹商店批量购买工具（LCU + 道聚城双通道，支持盲盒开箱） | 维护中 |
| [`ace5pro-dtbo-charging-tweaker`](https://github.com/Menghua-ovo/ace5pro-dtbo-charging-tweaker) | 早期 DTBO 充电修改工具，已由 DTBO Tweaker 取代 | 已归档 |
| [`Ace5Pro-Touch-Module`](https://github.com/Menghua-ovo/Ace5Pro-Touch-Module) | 早期触控采样率模块，功能已并入梦华工具箱 | 已归档 |

</details>

---

## 🔬 近期开发动态

- **2026-12-28 · 梦华工具箱 V3.0.1**：内核模块升级 `ko_abi=10`（沿用上游 `v2.5.0` Hook G 免改 DTBO 5A PPS 可选、双金丝雀巡检）；新增亮屏/解锁自动多级阶梯跳板恢复超频刷新率（通吃 DTBO OC 与 KO OC，支持息屏指纹秒解锁防漏触发）、第三方 `lz4kds` ZRAM 算法直选与独立模块自动让渡、临时 Root 安装脚本兜底，以及全站自绘 `mx-sheet` 底部弹层（零可见原生 `<select>`）。
- **2026-12-26 · 梦华工具箱 V3.0.0**：主控迁移为纯 `std` Rust 静态二进制 `menghua_core`（aarch64-musl，零外部 crate）；KO 升级 `ko_abi=7`；开机自动检测 DTBO 能力并刷新 OTA 基线；诊断包统一脱敏。
- **2026-12-22 · 梦华工具箱 V2.4.0**：新增实时限流归因与 OTA 自检联动（开机缓存 DTBO 能力，OTA 后提示补刷）。
- **2026-12-22 · DTBO Tweaker v1.1.0**：防砖加固（刷入 / 恢复前校验机型与分区大小、刷后回读 SHA-256）、体积瘦身、与工具箱联动。
- **2026-12-11 · 精粹商店助手 v2.8.5**：修复误杀客户端、列表去重。

---

## 🛠️ 技术栈与常用工具

<p>
  <img src="https://img.shields.io/badge/Android-3DDC84?style=flat-square&logo=android&logoColor=white" alt="Android" />
  <img src="https://img.shields.io/badge/Linux%20Kernel-FCC624?style=flat-square&logo=linux&logoColor=black" alt="Linux Kernel" />
  <img src="https://img.shields.io/badge/C-A8B9CC?style=flat-square&logo=c&logoColor=black" alt="C" />
  <img src="https://img.shields.io/badge/Rust-000000?style=flat-square&logo=rust&logoColor=white" alt="Rust" />
  <img src="https://img.shields.io/badge/Shell%20(mksh)-4EAA25?style=flat-square&logo=gnubash&logoColor=white" alt="Shell (mksh)" />
  <img src="https://img.shields.io/badge/Java-007396?style=flat-square&logo=openjdk&logoColor=white" alt="Java" />
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black" alt="JavaScript" />
  <img src="https://img.shields.io/badge/Bun-000000?style=flat-square&logo=bun&logoColor=white" alt="Bun" />
  <img src="https://img.shields.io/badge/GitHub%20Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white" alt="GitHub Actions" />
</p>

---

<div align="center">
  <sub>使用过程中如遇问题，请前往对应仓库提交 Issue 并附带系统版本与导出日志。</sub>
  <br />
  <sub>开源交流群：QQ 群 <a href="https://qm.qq.com/q/8QIkbbEARG"><b>Project MHT</b></a>（群号 1139289736）</sub>
</div>
