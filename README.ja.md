<p align="center"><a href="README.zh-CN.md">简体中文</a>　·　<strong>日本語</strong>　·　<a href="README.md">English</a></p>

![Circuit Designs · 電球を持った魚](.github/cover.png)

**Circuit Designs** には、EasyEDA Pro で作成した四つの回路設計プロジェクトを収録しています。LED が順番に点灯する仕組みから始めて、水槽用コントローラーの各回路がどのようにつながっているかをたどれます

## 四つのプロジェクト

**LED の順次点灯回路**　`circuits/led_sequence.epro`

タイマーやカウンターから LED の出力までをたどり、点灯の順序とタイミングを決める仕組みを調べます

**LED 基板**　`circuits/led_board.epro`

LED と周辺部品の回路図、フットプリント、基板上の配置を見比べ、回路図の接続が実際の基板にどう反映されるかを確認します

**プリント基板のレイアウト**　`circuits/board_layout.epro`

基板設計を中心に、基板の外形、部品の位置、配線に使う層を確認します

**水槽用コントローラー**　`circuits/fish_tank.epro`

コントローラーを中心に、電源、センサー、制御出力の各回路がどのように構成され、信号をやり取りするかを調べます

## 設計の読み方

EasyEDA Pro に `.epro` ファイルをインポートします。まず電源回路とコントローラーを見つけ、入出力のネットとインターフェースをたどります。最後に、回路図と基板上のフットプリントや部品配置を見比べます

アーカイブ内の `project.json` には、回路図シートと基板への参照が記録されています。`SHEET/`、`PCB/`、`SYMBOL/`、`FOOTPRINT/` には、それぞれシート、基板、シンボル、フットプリントのデータが入っています。ディレクトリ構成はプロジェクトによって異なります

`tests/test_circuits.py` は Python の標準ライブラリを使い、アーカイブの整合性、文字コード、回路図シートと基板への参照をチェックします

```sh
python -m unittest discover -s tests -v
```

このテストの対象はファイル構造に限られます。今回のリリースでは、エディターへのインポート、電気的ルールチェック（ERC）、デザインルールチェック（DRC）、シミュレーション、実機での動作は未検証です。コントローラー用のファームウェアは含まれていません

<p align="right"><a href="https://github.com/Flapflops3"><img src="./.github/flapflops-signature.png" width="128" alt="Flapflops"></a></p>
