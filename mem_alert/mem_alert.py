#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Soya Yuzawa
# SPDX-License-Identifier: BSD-3-Clause

import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64, String


def read_memory_usage_percent(meminfo_path: str = '/proc/meminfo') -> float:
    """Read /proc/meminfo and return memory usage percentage (0.0 - 100.0)."""
    mem_total = None
    mem_available = None
    mem_free = None

    with open(meminfo_path, 'r', encoding='utf-8') as f:
        for line in f:
            parts = line.split()
            if len(parts) < 2:
                continue
            key = parts[0].rstrip(':')
            if key == 'MemTotal':
                mem_total = float(parts[1])
            elif key == 'MemAvailable':
                mem_available = float(parts[1])
            elif key == 'MemFree':
                mem_free = float(parts[1])

    if mem_total is None or mem_total <= 0.0:
        raise ValueError('MemTotal not found or invalid in meminfo')

    available = mem_available if mem_available is not None else mem_free
    if available is None:
        raise ValueError('MemAvailable/MemFree not found in meminfo')

    used_percent = (1.0 - (available / mem_total)) * 100.0
    return max(0.0, min(100.0, used_percent))


class MemAlertNode(Node):
    """Monitor memory usage and publish percentage and 3-stage alert level."""

    def __init__(self):
        super().__init__('mem_alert')

        self.declare_parameter('warn_threshold', 70.0)
        self.declare_parameter('critical_threshold', 90.0)
        self.declare_parameter('interval', 1.0)
        self.declare_parameter('meminfo_path', '/proc/meminfo')

        self.pub_usage = self.create_publisher(
            Float64, 'memory_usage_percent', 10
        )
        self.pub_level = self.create_publisher(
            String, 'memory_level', 10
        )

        interval = float(self.get_parameter('interval').value)
        if interval <= 0.0:
            self.get_logger().warning(
                'interval must be > 0.0; falling back to 1.0 sec'
            )
            interval = 1.0

        self.timer = self.create_timer(interval, self.timer_callback)

    def _get_thresholds(self) -> tuple[float, float]:
        warn = float(self.get_parameter('warn_threshold').value)
        critical = float(self.get_parameter('critical_threshold').value)

        if warn > critical:
            self.get_logger().warning(
                f'warn_threshold ({warn}) > critical_threshold ({critical}); '
                'using critical_threshold for both'
            )
            warn = critical

        return warn, critical

    def evaluate_level(self, usage: float, warn: float, critical: float) -> str:
        if usage >= critical:
            return 'CRITICAL'
        if usage >= warn:
            return 'WARN'
        return 'OK'

    def timer_callback(self):
        meminfo_path = str(self.get_parameter('meminfo_path').value)
        try:
            usage = read_memory_usage_percent(meminfo_path)
        except Exception as e:
            self.get_logger().error(f'Failed to read memory info: {e}')
            return

        warn, critical = self._get_thresholds()
        level = self.evaluate_level(usage, warn, critical)

        usage_msg = Float64()
        usage_msg.data = round(usage, 2)
        self.pub_usage.publish(usage_msg)

        level_msg = String()
        level_msg.data = level
        self.pub_level.publish(level_msg)

        log_text = f'Memory: {usage_msg.data:.2f}% [{level}]'
        if level == 'CRITICAL':
            self.get_logger().error(log_text)
        elif level == 'WARN':
            self.get_logger().warning(log_text)
        else:
            self.get_logger().info(log_text)


def main(args=None):
    rclpy.init(args=args)
    node = MemAlertNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
