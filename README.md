# Tuzicad · 兔子看图

**Native. Lightweight. Offline-First.**  
原生、轻量、离线优先的 macOS CAD 审图工具，支持天正对象解析、钢筋符号显示和 [OLE 表格导出 Excel](#将-ole-表格导出为-excel)。

[官方网站](https://tuzilab.work/) · [交互对照](https://tuzilab.work/#preview) · [实机截图](#实机截图导览) · [兼容矩阵](docs/COMPATIBILITY.md) · [更新日志](docs/CHANGELOG.md) · [反馈与支持](FEEDBACK.md)

[![Mac 蓝底白图模式下的住宅标准层施工图，左侧为图层，右侧为图纸概览](docs/images/01-main-review-light.png)](https://tuzilab.work/)

<details>
<summary>同一张施工图在 iPad 和 iPhone 上的蓝底白图配色预览（模拟器）</summary>

<p align="center">
  <img src="docs/images/hero-ipad.png" width="72%" alt="iPad 横屏预览住宅标准层的电梯、楼梯和相邻户型">
  <img src="docs/images/hero-iphone.png" width="23%" alt="iPhone 竖屏预览同一张图的楼梯和电梯局部">
</p>

</details>

## 将 OLE 表格导出为 Excel

看图软件未解析 OLE 时，图纸中嵌入的 Excel 表格可能只剩外框。兔子看图能读出表头、单位和数值。选择「框选表格到 Excel」，连同外框选中整张表，预览后即可另存为可编辑的 `.xlsx` 文件。

![同一视口的经济技术指标表。左侧未解析 OLE，只剩外框。右侧已读出表格内容](docs/images/04-ole-excel.png)

这份经济技术指标表实测导出 **8 行 × 4 列**，保留了合并表头 `A1:D1`。可在 Excel 中核对建筑面积、容积率和停车位等指标。

[下载 Excel 样表](https://tuzilab.work/assets/products/rabbit-cad/showcase/ole-table.xlsx?v=31588c4b) · [仓库内样表](examples/ole/ole-table.xlsx) · [在官网拖动对比](https://tuzilab.work/#preview)（选择「05 · OLE 表格提取」）

## 产品概述

**Tuzicad（兔子看图）** 面向建筑、结构、机电与造价审图场景，致力于在 macOS 上提供无需虚拟机、无需 Windows 插件、离线只读打开 DWG 的原生体验。

底层读取助手采用 Rust 编写，画布基于 Swift 与 Metal 渲染，并独立实现天正自定义对象解析方案（最新支持 **T30 V2** 构件显示）。所有常规看图与测量操作均在本机离线完成，不上传图纸内容，也不修改源 DWG 文件。

## 核心特性

### 基础版（Core Viewer · 规划免费开放）
- **原生多格式只读打开**：支持 DWG、DXF、DWF、DWFx，集成 macOS 访达空格快速预览与缩略图。
- **自研天正对象解析**：不依赖 Windows 天正环境或第三方转码插件，内部样本构件显示覆盖接近 99%（含 T30 V2）。
- **内置中文大字体度量**：集成 11 种常用中文大字体标量度量，按需绘制汉字并保留西文与工程符号原始字形。
- **绘图顺序与遮罩还原**：针对性修复 Wipeout、多重引线背景遮罩与 DrawOrder 顺序，减少黑框与填充压字。
- **OLE 嵌入表格**可直接显示图纸中的经济技术指标表、说明表和相关单位。
- **四套底图主题**默认使用黑底原色，可切换至灰底护眼、蓝图模式或打印预览。
- **基础测量与检索**：支持捕捉测距、面积计算、文字查找、图层开关与多布局切换。

### 专业版（Pro · 规划中，1.0 验收后上线）
- **交付与导出**：无水印多布局 PDF 批量导出、算量 Excel 明细底稿。
- **审图与统计**：图框自动识别分页、图块智能识别与同点扣重、两点旋转配准叠图、跨布局意见报告。
- **受控 MCP 接口**：面向 WorkBuddy / Codex 等外部工作流提供只读查询、定位高亮与辅助汇总能力（不导出全量底层解码几何流）。

## 实机截图导览

### 天正对象与遮罩

取自同一张住宅施工图。左侧关闭天正对象预览，右侧开启后可见楼梯踏步、门窗编号和尺寸标注。

![同一张住宅施工图的楼梯间，关闭和开启天正对象预览的对照](docs/images/02-tangent-compare.png)

同一处节点，左侧填充穿过标注，右侧按绘图顺序执行 WIPEOUT 遮罩，文字从填充中显露出来。

![多重引线、填充与遮罩的绘图顺序对照](docs/images/03-wipeout-draworder.png)

### 四套底图主题

同一处住宅施工图局部，按从左到右、从上到下的顺序展示 **黑底原色（默认）**、**灰底护眼**、**蓝图模式**、**打印预览**。

![黑底原色、灰底护眼、蓝图模式和打印预览的同视口对照](docs/images/07-drawing-grounds.png)

窗口外观可以独立切换。下图固定使用灰底护眼，仅改变工具栏和侧栏的深浅。

![灰底护眼画布下的浅色界面和深色界面](docs/images/08-interface-appearance.png)

### 梁配筋与工程符号

左侧有 6 处钢筋符号显示为问号。右侧按 TSSD 字族匹配字形后，梁纵筋、箍筋的级别与直径可以一起核对。

![同一处梁配筋标注的字形恢复对照](docs/images/12-rebar-symbols.png)

[查看两组梁配筋实图局部](docs/images/13-rebar-details.png) · [查看缺失 SHX 对 m²、m³ 和 ¥ 的影响](docs/images/09-missing-font.png)

### 取景、分页与诊断

| 最小视口锁定 | 远端图元预警 |
| --- | --- |
| ![连续缩小至下限后，主体保持可见](docs/images/10-minimum-view.png) | ![显示全部图元与优先显示主体的差异](docs/images/11-distant-objects.png) |
| 缩小到下限时自动居中，保持图纸主体可见。 | 打开时优先显示主体，在读图日志中定位远端图元。 |

| 图框分页与图块扣重 | 读取报告与一致性检查 |
| --- | --- |
| ![图框分页预览与同点扣重明细](docs/images/05-titleblock-takeoff.png) | ![读取报告与一致性检查窗口](docs/images/06-reading-report.png) |
| 自动识别 3 个图框。113 个插入点中有 2 个同类同点重复项，扣重后为 111 个。 | 查看缺失字型、外部参照和异常对象，按需另存修复副本。 |

## 系统要求与安装

| 项目 | 要求 |
|---|---|
| **操作系统** | macOS 14.0（Sonoma）或更高版本 |
| **处理器** | Apple Silicon（M 系列，优先支持） |
| **当前状态** | 内部验证构建 `0.73.0`，尚未开放公开下载 |

正式公证安装包发布后，将直接通过官网与 GitHub Releases 分发。若使用非 App Store 直发测试包且遇到 macOS Gatekeeper 首次启动提示，可将应用拖入「应用程序」后在终端执行：

```bash
xattr -rd com.apple.quarantine /Applications/Tuzicad.app
```

## 架构与基准测试

以下为已归档的内部基准测试口径（不含任何第三方或真实项目隐私信息）：

| 指标 | 构建对比 | 测试口径 | 结果 |
|---|---|---|---|
| **对象分页内存** | `0.56` → `0.57` | 467 张回归样本（其中 70 张触发分页），仅统计读取进程物理峰值中位数 | `170.35 MiB` → **`80.85 MiB`** |
| **连续平移耗时** | `0.58` 合版 | 22 张高密度图三轮离屏平移 P95 中位数（未含显示刷新） | `5.00 ms` → **`3.64 ms`** |
| **中文免 SHX** | `0.73.0` | 完整字库模式内置 11 种中文大字体标量度量，汉字按需绘制 | 已合入验证 |

更多测试方法、慢例记录与天正兼容分类状态，请见 [docs/BENCHMARKS.md](docs/BENCHMARKS.md) 与 [docs/COMPATIBILITY.md](docs/COMPATIBILITY.md)。

## 已知边界与免责声明

1. **原图只读**。看图、测量与表格提取均保留源文件，Excel 表格单独保存。
2. **工程复核责任**：图纸版本、自定义代理对象、缺失字体、外部参照与单位设置均可能影响显示与统计结果。用于施工、计价或审图结论前，请以正式签发图纸为准并由专业人员复核。
3. **隐私与数据**：普通看图默认本地离线执行，不上传原图。提交问题反馈时，请勿附带未经授权的工程文件或包含项目隐私的截图。
4. **开源组件与许可**：基础 DWG 读取复用部分开源组件能力（如 `acadrust`）。随安装包提供离线“开源许可与对应源码”导出入口。

## 文档导航

[版本记录](docs/CHANGELOG.md) · [图纸兼容矩阵](docs/COMPATIBILITY.md) · [性能基准](docs/BENCHMARKS.md) · [问题反馈](FEEDBACK.md) · [申请内测](https://tuzilab.work/#updates)
