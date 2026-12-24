#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Soya Yuzawa
# SPDX-License-Identifier: BSD-3-Clause

import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64, String
from std_srvs.srv import Trigger


class MemAlertNode(Node):
    def __init__(self):
        super().__init__('mem_alert')

        self.declare_parameter('warn_threshold', 70.0)
        self.declare_parameter('critical_threshold', 90.0)
        self.declare_parameter('interval', 1.0)
        self.declare_parameter('meminfo_path', '/proc/meminfo')

        self.usage_pub = self.create_publisher(Float64, 'memory_usage_percent', 10)
        self.level_pub = self.create_publisher(String, 'memory_level', 10)

        self.max_usage = 0.0
        self.srv = self.create_service(Trigger, 'get_max_memory', self.get_max_callback)

        interval = self.get_parameter('interval').value
        if interval <= 0.0:
            self.get_logger().warn('interval must be > 0.0; using 1.0')
            interval = 1.0

        self.timer = self.create_timer(interval, self.timer_callback)

    def read_memory_usage(self, path):
        mem_total = None
        mem_available = None
        try:
            with open(path, 'r', encoding='utf-8') as f:
                for line in f:
                    if line.startswith('MemTotal:'):
                        mem_total = float(line.split()[1])
                    elif line.startswith('MemAvailable:'):
                        mem_available = float(line.split()[1])
            if mem_total is None or mem_available is None or mem_total <= 0.0:
                return None
            return (mem_total - mem_available) / mem_total * 100.0
        except OSError:
            return None

    def timer_callback(self):
        path = self.get_parameter('meminfo_path').value
        usage = self.read_memory_usage(path)
        if usage is None:
            self.get_logger().error(f'Failed to read memory info from {path}')
            return

        if usage > self.max_usage:
            self.max_usage = usage

        warn_th = self.get_parameter('warn_threshold').value
        crit_th = self.get_parameter('critical_threshold').value
        if warn_th > crit_th:
            self.get_logger().warn(
                f'warn_threshold ({warn_th}) > critical_threshold ({crit_th}); '
                'using critical_threshold for both'
            )
            warn_th = crit_th

        if usage >= crit_th:
            level = 'CRITICAL'
            self.get_logger().error(f'Memory: {usage:.2f}% [{level}]')
        elif usage >= warn_th:
            level = 'WARN'
            self.get_logger().warn(f'Memory: {usage:.2f}% [{level}]')
        else:
            level = 'OK'
            self.get_logger().info(f'Memory: {usage:.2f}% [{level}]')

        usage_msg = Float64()
        usage_msg.data = round(usage, 2)
        self.usage_pub.publish(usage_msg)

        level_msg = String()
        level_msg.data = level
        self.level_pub.publish(level_msg)

    def get_max_callback(self, request, response):
        response.success = True
        response.message = f'Max memory usage: {self.max_usage:.2f}%'
        return response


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
