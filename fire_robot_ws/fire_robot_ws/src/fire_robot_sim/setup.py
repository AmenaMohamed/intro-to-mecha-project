import os
from glob import glob
from setuptools import find_packages, setup

package_name = 'fire_robot_sim'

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
    description='Cable-free simulation: fake sensors and odometry',
    license='Apache-2.0',
    entry_points={
        'console_scripts': [
            'fake_sensor = fire_robot_sim.fake_sensor:main',
            'odom_node = fire_robot_sim.odom_node:main'
        ],
    },
)
