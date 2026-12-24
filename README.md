# mem_alert

![test](https://github.com/soso-28/mem_alert/actions/workflows/test.yml/badge.svg)

システムのメモリ使用率を監視し、使用率に応じて3段階のアラート（`OK` / `WARN` / `CRITICAL`）を出力する ROS 2 パッケージです。

## 動作環境
* Ubuntu 24.04
* ROS 2 Jazzy

## インストール
```bash
$cd ~/ros2_ws/src$ git clone git@github.com:soso-28/mem_alert.git
$ cd ~/ros2_ws
$colcon build --packages-select mem_alert$ source ~/ros2_ws/install/setup.bash
```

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

例：
```bash
$ ros2 launch mem_alert mem_alert.launch.py warn_threshold:=60.0 critical_threshold:=80.0 interval:=2.0
```

## テスト
```bash
$ ~/ros2_ws/src/mem_alert/test/test.bash ~
```

## ライセンス
* このソフトウェアパッケージは、3条項BSDライセンスの下、再頒布および使用が許可されます。
* © 2026 Soya Yuzawa
