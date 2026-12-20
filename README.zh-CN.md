<p align="center"><strong>简体中文</strong>　·　<a href="README.ja.md">日本語</a>　·　<a href="README.md">English</a></p>

# 电路设计 · Circuit Designs

用不同规模的电路练习元件选择、原理图连接和 PCB 布局，是这组作品的共同目的。简单的灯光电路用于理解信号与驱动，鱼缸控制工程则把多个功能模块放进同一个设计中。

### 四份工程

**`circuits/led_sequence.epro` — 流水灯。** 观察定时与计数相关器件如何连接到灯光输出，从连续变化的输出理解电路时序。

**`circuits/led_board.epro` — LED 板。** 查看 LED 与周边元件的原理图、封装和板级布置，练习从连接关系到 PCB 的表达。

**`circuits/board_layout.epro` — PCB 布局。** 这份文件以 PCB 为主体，适合检查板框、元件位置和连线层次。

**`circuits/fish_tank.epro` — 鱼缸控制。** 围绕控制器组织供电、检测与控制输出等模块，观察较复杂原理图的模块划分和信号连接。

### 阅读设计的顺序

使用嘉立创 EDA 专业版导入 `.epro` 工程。先识别供电和控制器，再沿网络查看输入、输出以及接口，最后对照 PCB 中的封装与布局。容器内的 `project.json` 记录图页与板文件关系，`SHEET/`、`PCB/`、`SYMBOL/` 和 `FOOTPRINT/` 分别保存图页、板、符号与封装数据；各工程包含的目录有所不同。

`tests/test_circuits.py` 使用 Python 标准库检查四份归档的完整性、文本编码以及图页和 PCB 引用：

```sh
python -m unittest discover -s tests -v
```

这些检查只验证文件结构。工程尚未在本次发布中完成 EDA 编辑器、ERC/DRC、仿真或实物验证，控制电路也没有配套固件。

<p align="right"><a href="https://github.com/Flapflops3"><img src="./.github/flapflops-signature.png" width="128" alt="Flapflops"></a></p>
