#!/bin/bash -xv
# SPDX-FileCopyrightText: 2026 Soya Yuzawa
# SPDX-License-Identifier: BSD-3-Clause

dir=~
[ "$1" != "" ] && dir="$1"

source /opt/ros/jazzy/setup.bash
cd "$dir/ros2_ws"
colcon build --packages-select mem_alert
source "$dir/ros2_ws/install/setup.bash"

# 1. OK のテスト（しきい値を高くして通常メモリ使用率が OK になるか）
timeout 5 ros2 launch mem_alert mem_alert.launch.py warn_threshold:=99.0 critical_threshold:=99.5 > /tmp/mem_alert_ok.log 2>&1
cat /tmp/mem_alert_ok.log
grep -q '\[OK\]' /tmp/mem_alert_ok.log || exit 1

# 2. WARN のテスト（warn を 0.0、critical を 99.9 にして WARN が出るか）
timeout 5 ros2 launch mem_alert mem_alert.launch.py warn_threshold:=0.0 critical_threshold:=99.9 > /tmp/mem_alert_warn.log 2>&1
cat /tmp/mem_alert_warn.log
grep -q '\[WARN\]' /tmp/mem_alert_warn.log || exit 1

# 3. CRITICAL のテスト（critical を 0.0 にして CRITICAL が出るか）
timeout 5 ros2 launch mem_alert mem_alert.launch.py warn_threshold:=0.0 critical_threshold:=0.0 > /tmp/mem_alert_crit.log 2>&1
cat /tmp/mem_alert_crit.log
grep -q '\[CRITICAL\]' /tmp/mem_alert_crit.log || exit 1
