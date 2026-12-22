<p align="center">
  <img src="assets/tuzi.png" width="88" height="88" alt="兔子看图图标">
</p>
<h1 align="center">兔子看图 · Tuzicad</h1>
<p align="center">
  给用 Mac 核图的建筑师和工程师：打开天正 DWG，看清这次改图到底动了哪里。<br>
  <sub>Native macOS DWG viewer for offline review, Tangent drawings, and revision checks.</sub>
</p>
<p align="center">
  <a href="https://tuzilab.work/">官网</a>　·　
  <a href="https://tuzilab.work/#updates">内测申请</a>　·　
  <a href="COMPATIBILITY.md">兼容记录</a>　·　
  <a href="FEEDBACK.md">反馈指南</a>
</p>

本仓库公开可复算的工程图解、五点坐标与独立脚本，无需安装客户端就能跑通一次改图复核。客户端目前处于内测阶段。

## 改版图转了 90°、门宽没变，门洞到底动没动？

新旧两版原点不同。按顺序看图：先用 A、B 两个轴网交点对齐，再用未参与对齐的 C 点复核整图，最后对比门洞两端 D、E。

![平面图对齐示意：蓝色虚线为旧版门洞，橙色实线为新版门洞，两者净宽均为 900 mm，新版整体向右平移 300 mm。](examples/door-shift/overlay.svg)

D、E 两端都向右移动了 **300 mm**，净宽仍是 **900 mm**。核图只量门宽很容易漏掉整体位移。

[计算步骤](examples/door-shift/README.md)　·　[五点坐标 CSV](examples/door-shift/points.csv)　·　[Python 复算脚本](examples/door-shift/check.py)

示例使用标准合成坐标，脚本直接读取 CSV，Python 3.9+ 零依赖即可运行。

```sh
python3 examples/door-shift/check.py
```

## 多端进度

| 设备 | 适用场景与进展 |
| --- | --- |
| **Mac** | 桌面核图、测量与改图对照（Apple 芯片优先） |
| **iPad** | 工地现场查节点与大图浏览（真机验证中） |
| **iPhone** | 临时查尺寸与标注（小屏适配中） |

想在 Mac 上试用客户端可前往[官网申请内测](https://tuzilab.work/#updates)；遇到图纸显示差异可查阅[兼容记录](COMPATIBILITY.md)。

---

**授权说明**：仅 [`examples/door-shift/check.py`](examples/door-shift/check.py) 采用 [MIT](examples/door-shift/LICENSE) 协议；[`points.csv`](examples/door-shift/README.md#使用范围) 允许署名复用（Ultraw / Tuzicad · 门洞位移合成示例）。客户端与自研内核闭源，品牌名称、插图与文案保留所有权利。
