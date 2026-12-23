# Tuzicad · 图纸兼容矩阵

[官网兼容矩阵](https://tuzilab.work/lab/compat/tangent.html) · [版本记录](CHANGELOG.md) · [性能基准](BENCHMARKS.md)

下表保留 Mac 0.73.0 的验证范围。Mac 0.122.0 与 iPad 0.1.8 的本轮实测见[版本记录](CHANGELOG.md)。对照时选用同一版 DWG 与出图 PDF 或同源 T3，先对齐楼层、视口和比例，再检查下列五项。

| 类别 | 已覆盖的场景 | 重点复核与已知限制 |
| --- | --- | --- |
| 天正版本 | T9、T20 系列、T30 V1、T30 V2 的构件显示。可单独切换天正对象预览。 | 逐项核对墙端、洞口、门扇、弧形幕墙、组合标注和立管。覆盖情况取决于对象类型和保存版本。自定义代理、空组合标注和引线末段方向需单独检查。 |
| 中文字体与符号 | 完整模式内置 11 个中文大字体的度量数据，汉字按需绘制。 | 逐字核对门窗编号、钢筋符号、图签边界及旋转文字。西文和特殊符号仍依赖对应小字体，缺字时先查看读取报告。 |
| 遮罩与绘图顺序 | WIPEOUT、标准多重引线背景、墙线与填充叠放。 | 检查文字下方是否露出填充、遮罩是否变成黑框。反向或边界不可靠的遮罩会跳过整块覆盖。自定义箭头和曲线引线可能有差异。 |
| OLE 嵌入对象 | 读取图纸中嵌入的 Excel 表格。框选完整表格后可预览并另存为 `.xlsx`。 | 框选时包含四条外边，避开相邻图线。导出后核对合并单元格、单位和数值。公式读取文件中保存的结果，缺少缓存时应回原表核对。 |
| 图框与分页 | 后台识别图框，支持横竖混排、白纸模拟和独立打印预览。 | 核对图名、图号、页序与四边裁切。用已知长度复核比例。缺少独立图名时，自动核对可能不完整。 |

## 功能对照

- [天正对象对照](images/02-tangent-compare.png) 对比[关闭预览](images/ba-tangent-before.png)与[开启预览](images/ba-tangent-after.png)时楼梯踏步、门窗编号和尺寸标注的显示差异。
- [遮罩与绘图顺序](images/03-wipeout-draworder.png) 按绘图顺序处理 WIPEOUT 遮罩，避免填充线穿过标注文字。
- [OLE 解析对照](images/04-ole-excel.png) 未解析 OLE 时只显示外框，解析后可查看完整表格。用「框选表格到 Excel」导出的[样表](../examples/ole/ole-table.xlsx)为 8 行 × 4 列，表头合并范围为 `A1:D1`。
- [图框与统计](images/05-titleblock-takeoff.png) 自动识别 3 个图框并分页。统计范围为全图，113 个原始插入点中有 2 个同类同点重复项，扣重后为 111 个。
- [读取报告与一致性检查](images/06-reading-report.png) 查看缺失的外部参照和字型，定位异常对象。

看图与检查保持原图只读。生成修复副本需要单独操作，DWG 副本只保留重建的可见二维模型。发现显示差异时，可通过[邮件](mailto:support@tuzilab.work)提供软件版本、图纸来源版本、构件类型与脱敏局部。

## 结构配筋与工程单位

- [梁配筋标注](images/12-rebar-symbols.png) 旧规则未识别 TSSD 的 U+E530、U+E532 和 U+E533，6 处钢筋符号显示为方框问号。0.73.0 在对应字族内分别匹配 130、132 和 133 号字形。相同编码在其他字族中可能有不同含义。
- [两组梁配筋标注](images/13-rebar-details.png) 对比 SHX 字形映射修正前后的纵筋、箍筋、竖排标注和下划线。
- [工程量与材料费](images/09-missing-font.png) 左侧缺少指定的小字体，右侧补齐配套 SHX 后重新打开。可见 m²、m³ 和 ¥ 的差异。

## 视口与配色

- [最小视口锁定](images/10-minimum-view.png) 缩小到下限时自动居中，保持图纸主体可见。
- [远端图元预警](images/11-distant-objects.png) 打开图纸时优先显示主体，可在读图日志里查看全部或逐个定位。
- [四套底图主题](images/07-drawing-grounds.png)依次为[黑底原色（默认）](images/ground-black.png)、[灰底护眼](images/ground-gray.png)、[蓝图模式](images/ground-blueprint.png)和[打印预览](images/ground-print.png)。
- [界面外观](images/08-interface-appearance.png)使用灰底护眼，独立切换浅色与深色界面。
