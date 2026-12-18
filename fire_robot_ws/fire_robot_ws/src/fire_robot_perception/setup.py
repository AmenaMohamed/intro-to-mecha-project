import os
from glob import glob
from setuptools import find_packages, setup

package_name = 'fire_robot_perception'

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
    description='Fire localization from flame sensors and ultrasonic',
    license='Apache-2.0',
    entry_points={
        'console_scripts': [
            'fire_locator = fire_robot_perception.fire_locator:main'
        ],
    },
)
