#!/bin/bash -xv
# SPDX-FileCopyrightText: 2026 Soya Yuzawa
# SPDX-License-Identifier: BSD-3-Clause

dir=~
[ "$1" != "" ] && dir="$1"

source /opt/ros/jazzy/setup.bash
cd "$dir/ros2_ws"
colcon build --packages-select mem_alert
source "$dir/ros2_ws/install/setup.bash"

# 1. OKテスト
timeout 5 ros2 launch mem_alert mem_alert.launch.py warn_threshold:=99.0 critical_threshold:=99.5 > /tmp/mem_alert_ok.log 2>&1
cat /tmp/mem_alert_ok.log
grep -q '\[OK\]' /tmp/mem_alert_ok.log || exit 1

# 2. WARNテスト
timeout 5 ros2 launch mem_alert mem_alert.launch.py warn_threshold:=0.0 critical_threshold:=99.9 > /tmp/mem_alert_warn.log 2>&1
cat /tmp/mem_alert_warn.log
grep -q '\[WARN\]' /tmp/mem_alert_warn.log || exit 1

# 3. CRITICALテスト
timeout 5 ros2 launch mem_alert mem_alert.launch.py warn_threshold:=0.0 critical_threshold:=0.0 > /tmp/mem_alert_crit.log 2>&1
cat /tmp/mem_alert_crit.log
grep -q '\[CRITICAL\]' /tmp/mem_alert_crit.log || exit 1

# 4. 異常値テスト(warn>critical)
timeout 5 ros2 launch mem_alert mem_alert.launch.py warn_threshold:=95.0 critical_threshold:=80.0 > /tmp/mem_alert_thresh.log 2>&1
cat /tmp/mem_alert_thresh.log
grep -q 'warn_threshold' /tmp/mem_alert_thresh.log || exit 1

# 5. サービス確認テスト
ros2 launch mem_alert mem_alert.launch.py > /tmp/mem_alert_srv.log 2>&1 &
pid=$!
sleep 2
timeout 5 ros2 service call /get_max_memory std_srvs/srv/Trigger > /tmp/mem_alert_srv_res.log 2>&1
kill $pid 2>/dev/null || true
cat /tmp/mem_alert_srv_res.log
grep -q 'Max memory usage:' /tmp/mem_alert_srv_res.log || exit 1
