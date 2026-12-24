#!/bin/bash
# SPDX-FileCopyrightText: 2026 Soya Yuzawa
# SPDX-License-Identifier: BSD-3-Clause

dir=~
[ "$1" != "" ] && dir="$1"

cd "$dir/ros2_ws"
colcon build
source "$dir/ros2_ws/install/setup.bash"

timeout 10 ros2 launch mem_alert mem_alert.launch.py > /tmp/mem_alert.log 2>&1

grep -q 'Memory:' /tmp/mem_alert.log
