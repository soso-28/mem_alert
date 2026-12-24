#!/bin/bash -xv
# SPDX-FileCopyrightText: 2026 Soya Yuzawa
# SPDX-License-Identifier: BSD-3-Clause

dir=~
[ "$1" != "" ] && dir="$1"

source /opt/ros/jazzy/setup.bash
cd "$dir/ros2_ws"
colcon build --packages-select mem_alert
source "$dir/ros2_ws/install/setup.bash"

timeout 10 ros2 launch mem_alert mem_alert.launch.py > /tmp/mem_alert.log 2>&1
cat /tmp/mem_alert.log

grep -q 'Memory:' /tmp/mem_alert.log
