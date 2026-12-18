"""behavior_node  --  owner: Member 4

State machine: SEARCH, APPROACH, EXTINGUISH, STOP.

Subscribes: /fire_pose, /ultrasonic
Publishes:  /cmd_vel, /pump_cmd

TODO:
  - Implement the four states and their transitions
  - Keep a safe distance from the fire / obstacles
  - Publish drive and pump commands
  - Define main() (it is the console_scripts entry point in setup.py)
"""
