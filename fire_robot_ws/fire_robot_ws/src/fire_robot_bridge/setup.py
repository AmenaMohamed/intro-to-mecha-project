import os
from glob import glob
from setuptools import find_packages, setup

package_name = 'fire_robot_bridge'

setup(
    name=package_name,
    version='0.1.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='fire_robot_team',
    maintainer_email='team@example.com',
    description='Serial bridge between the Arduino and ROS 2 topics',
    license='Apache-2.0',
    entry_points={
        'console_scripts': [
            'bridge_node = fire_robot_bridge.bridge_node:main'
        ],
    },
)
