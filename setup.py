# SPDX-FileCopyrightText: 2026 Soya Yuzawa
# SPDX-License-Identifier: BSD-3-Clause

from glob import glob
import os

from setuptools import find_packages, setup

package_name = 'mem_alert'

setup(
    name=package_name,
    version='0.1.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'),
            glob('launch/*.launch.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Soya Yuzawa',
    maintainer_email='sayetangze000@gmail.com',
    description='Monitor system memory usage and publish 3-stage alert levels (OK/WARN/CRITICAL).',
    license='BSD-3-Clause',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'mem_alert = mem_alert.mem_alert:main',
        ],
    },
)
