"""bridge_node  --  owner: Member 1

Connects the Arduino serial link to ROS 2 topics.

Subscribes: /cmd_vel, /pump_cmd
Publishes:  /flame_sensors, /ultrasonic

TODO:
  - Open the serial port (port, baud as parameters)
  - Parse incoming lines: f1,f2,f3,dist
  - Convert cmd_vel to signed PWM and send: pwmL,pwmR,pump
  - Stop motors on shutdown / when commands time out
  - Define main() (it is the console_scripts entry point in setup.py)
"""
