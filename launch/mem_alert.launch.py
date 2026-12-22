# SPDX-FileCopyrightText: 2026 Soya Yuzawa
# SPDX-License-Identifier: BSD-3-Clause

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    warn_arg = DeclareLaunchArgument(
        'warn_threshold',
        default_value='70.0',
        description='Warning threshold in percent'
    )
    critical_arg = DeclareLaunchArgument(
        'critical_threshold',
        default_value='90.0',
        description='Critical threshold in percent'
    )
    interval_arg = DeclareLaunchArgument(
        'interval',
        default_value='1.0',
        description='Publish interval in seconds'
    )

    node = Node(
        package='mem_alert',
        executable='mem_alert',
        name='mem_alert',
        output='screen',
        parameters=[{
            'warn_threshold': LaunchConfiguration('warn_threshold'),
            'critical_threshold': LaunchConfiguration('critical_threshold'),
            'interval': LaunchConfiguration('interval'),
        }],
    )

    return LaunchDescription([
        warn_arg,
        critical_arg,
        interval_arg,
        node,
    ])
