# mem_alert

![test](https://github.com/soso-28/mem_alert/actions/workflows/test.yml/badge.svg)

システムのメモリ使用率を監視し、使用率に応じて3段階のアラート（`OK` / `WARN` / `CRITICAL`）を出力・配信する ROS 2 パッケージです。

## 動作環境
- Ubuntu 24.04
- ROS 2 Jazzy

## インストール
```bash
$cd ~/ros2_ws/src$ git clone git@github.com:soso-28/mem_alert.git
$ cd ~/ros2_ws
$colcon build --packages-select mem_alert$ source ~/ros2_ws/install/setup.bash
```

## ノードとトピック

### ノード
- `mem_alert`: `/proc/meminfo` などから定期的にシステムのメモリ使用率を取得し、しきい値に応じたアラートレベルをログ出力およびトピック配信します。

### パブリッシュするトピック
| トピック名 | メッセージ型 | 説明 |
|---|---|---|
| `memory_usage_percent` | `std_msgs/msg/Float64` | 現在のメモリ使用率（%）。小数第2位まで丸めて出力 |
| `memory_level` | `std_msgs/msg/String` | メモリ使用率に応じたアラートレベル（`OK` / `WARN` / `CRITICAL`） |

## 実行方法
```bash
$ ros2 launch mem_alert mem_alert.launch.py
```

### パラメータ
launch 実行時に引数で変更できます。

| パラメータ名 | デフォルト値 | 説明 |
|---|---|---|
| `warn_threshold` | `70.0` | `WARN` と判定するメモリ使用率（%） |
| `critical_threshold` | `90.0` | `CRITICAL` と判定するメモリ使用率（%） |
| `interval` | `1.0` | 監視・出力間隔（秒） |
| `meminfo_path` | `/proc/meminfo` | 読み込むメモリ情報ファイルのパス |

実行例:
```bash
$ ros2 launch mem_alert mem_alert.launch.py warn_threshold:=60.0 critical_threshold:=80.0 interval:=2.0
```

## テスト
```bash
$ bash ~/ros2_ws/src/mem_alert/test/test.bash ~
```

## ライセンス
- このソフトウェアパッケージは、3条項 BSD ライセンスの下、再頒布および使用が許可されます。
- © 2026 Soya Yuzawa
