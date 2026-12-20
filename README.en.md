<p align="center"><a href="README.zh-CN.md">简体中文</a>　·　<a href="README.ja.md">日本語</a>　·　<a href="README.md">English</a></p>

# Circuit Designs

These projects use circuits of different sizes to explore component selection, schematic connections and PCB layout. The lighting exercises focus on signals and outputs; the aquarium controller brings several functional blocks into one design.

### The four projects

**`circuits/led_sequence.epro` — LED sequencer.** Follow the timing and counting components through to the lighting outputs to study circuit sequencing.

**`circuits/led_board.epro` — LED board.** Inspect the schematic, footprints and board placement to connect logical wiring with a physical layout.

**`circuits/board_layout.epro` — PCB layout.** A board-focused exercise for examining outlines, component positions and connection layers.

**`circuits/fish_tank.epro` — Aquarium controller.** Explore the organization of power, sensing and control-output blocks around a controller.

### Reading a design

Import an `.epro` file into EasyEDA Pro. Identify power and controller blocks, trace input/output nets and interfaces, then compare the schematic with footprints and placement on the PCB. Inside the archive, `project.json` records sheet and board references; `SHEET/`, `PCB/`, `SYMBOL/` and `FOOTPRINT/` store the corresponding design objects. Not every project contains every directory.

`tests/test_circuits.py` uses the Python standard library to check archive integrity, text encoding, and sheet/PCB references:

```sh
python -m unittest discover -s tests -v
```

These checks establish file structure only. Editor import, ERC/DRC, simulation and hardware operation have not been verified for this release. Controller firmware is not included.

<p align="right"><a href="https://github.com/Flapflops3"><img src="./.github/flapflops-signature.png" width="128" alt="Flapflops"></a></p>
