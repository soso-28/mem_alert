# mem_alert

![test](https://github.com/soso-28/mem_alert/actions/workflows/test.yml/badge.svg)

システムのメモリ使用率を監視し、使用率に応じて3段階のアラート（`OK` / `WARN` / `CRITICAL`）を出力・配信する ROS 2 パッケージです。

## 動作環境
- Ubuntu 24.04
- ROS 2 Jazzy

## インストール
```bash
$ cd ~/ros2_ws/src
$ git clone git@github.com:soso-28/mem_alert.git
$ cd ~/ros2_ws
$ colcon build --packages-select mem_alert
$ source ~/ros2_ws/install/setup.bash
```

## ノードとトピック・サービス

### ノード
- `mem_alert`: `/proc/meminfo` などから定期的にシステムのメモリ使用率を取得し、しきい値に応じたアラートレベルをログ出力およびトピック配信します。

### パブリッシュするトピック
| トピック名 | メッセージ型 | 説明 |
|---|---|---|
| `memory_usage_percent` | `std_msgs/msg/Float64` | 現在のメモリ使用率（%）。小数第2位まで丸めて出力 |
| `memory_level` | `std_msgs/msg/String` | メモリ使用率に応じたアラートレベル（`OK` / `WARN` / `CRITICAL`） |

### 提供するサービス
| サービス名 | サービス型 | 説明 |
|---|---|---|
| `get_max_memory` | `std_srvs/srv/Trigger` | 起動中における最大のメモリ使用率（%）を返す |

## 実行方法
```bash
$ ros2 launch mem_alert mem_alert.launch.py
```

### 出力例
```text
[INFO] [mem_alert-1]: process started with pid [12345]
[mem_alert-1] [INFO] [1700000000.000000000] [mem_alert]: Memory: 42.35% [OK]
[mem_alert-1] [WARN] [1700000001.000000000] [mem_alert]: Memory: 75.10% [WARN]
[mem_alert-1] [ERROR] [1700000002.000000000] [mem_alert]: Memory: 92.40% [CRITICAL]
```

### トピックの確認例
別ターミナルで `setup.bash` を読み込んでから、以下を実行すると配信されている値を確認できます。
```bash
$ source /opt/ros/jazzy/setup.bash
$ source ~/ros2_ws/install/setup.bash
$ ros2 topic echo /memory_usage_percent
```
もう一方のトピックを確認する場合は、以下を実行します。
```bash
$ ros2 topic echo /memory_level
```

### サービスの確認例
別ターミナルで `setup.bash` を読み込んでから、以下を実行すると起動中の最大メモリ使用率を確認できます。
```bash
$ source /opt/ros/jazzy/setup.bash
$ source ~/ros2_ws/install/setup.bash
$ ros2 service call /get_max_memory std_srvs/srv/Trigger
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
`OK` / `WARN` / `CRITICAL` の3段階判定、しきい値の異常値（`warn_threshold > critical_threshold`）時の警告動作、および `get_max_memory` サービスの応答を確認します。
```bash
$ bash ~/ros2_ws/src/mem_alert/test/test.bash ~
```

## ライセンス
- このソフトウェアパッケージは、3条項 BSD ライセンスの下、再頒布および使用が許可されます。
- © 2026 Soya Yuzawa
