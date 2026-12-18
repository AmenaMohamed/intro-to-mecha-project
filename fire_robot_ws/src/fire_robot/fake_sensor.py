"""fake_sensor  --  owner: Member 5

Replaces the Arduino at home: fake fire + fake sensor readings.

Subscribes: /cmd_vel (optional, for robot pose)
Publishes:  /flame_sensors, /ultrasonic

TODO:
  - Define a fake fire position and robot pose
  - Compute flame and ultrasonic readings from the geometry
  - Define main() (it is the console_scripts entry point in setup.py)
"""
