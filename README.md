<p align="center">
  <img src="assets/tuzi.png" width="88" height="88" alt="兔子看图图标">
</p>
<h1 align="center">兔子看图 · Tuzicad</h1>
<p align="center">
  在 Mac 上离线打开 DWG，核对天正墙体、门窗和中文标注。<br>
  <sub>Native DWG viewer for Mac · Offline viewing and drawing comparison</sub>
</p>
<p align="center">
  <a href="https://tuzilab.work/">产品官网</a>　·　
  <a href="https://tuzilab.work/#updates">申请内测</a>　·　
  <a href="COMPATIBILITY.md">兼容性记录</a>　·　
  <a href="FEEDBACK.md">反馈问题</a>
</p>

**内测中，暂未开放公开下载。** 这里分享看图案例、验证方法和独立开源脚本。无需安装客户端就能动手复算。

## 两版图旋转了 90°，门洞到底移了多少？

新版平面换了原点，方向也变了。把两张图的 A、B 两个轴网交点对齐，再用第三个交点 C 检查，就能在同一坐标系里比较门洞左右两端。

![合成平面图。蓝色虚线表示旧门，橙色实线表示新门。门洞右移 300 毫米，宽度仍为 900 毫米。](examples/door-shift/overlay.svg)

**D、E 两端都向右移动 300 mm，门洞宽度仍为 900 mm。** 如果只量门宽，就会漏掉这次改动。

[看五个点的计算过程](examples/door-shift/README.md)　·　[查看坐标 CSV](examples/door-shift/points.csv)　·　[查看 Python 脚本](examples/door-shift/check.py)

在仓库根目录用 Python 3.9 或更高版本运行，无需安装依赖。

```sh
python3 examples/door-shift/check.py
```

上图和坐标均为合成示例，用于演示复核方法。脚本只读 CSV，不读取 DWG，也不测量客户端精度。

## 从办公桌到现场

| 设备 | 使用场景 | 当前进度 |
| --- | --- | --- |
| Mac | 对照两版图纸，查文字、量距离、核对天正门窗和墙体 | 内部测试 |
| iPad | 现场放大节点、切换大图、查看外部参照 | 触控与大图验证中 |
| iPhone | 临时打开图纸，查局部尺寸和标注 | 小屏适配中 |

看到门洞被墙线穿过、中文标注错位或局部空白？先看[对应的核对方法与已知限制](COMPATIBILITY.md)，再用[文字反馈](FEEDBACK.md)。请勿在公开 Issue 中上传工程图纸、截图或日志。

## 开放范围

[复算脚本](examples/door-shift/check.py)采用 [MIT 许可](examples/door-shift/LICENSE)，[合成坐标](examples/door-shift/points.csv)可按[数据使用说明](examples/door-shift/README.md#使用范围)复用。兔子看图客户端和自研读图内核保持闭源。品牌图标、插图与文案保留权利。
