"""fire_locator  --  owner: Member 3

Estimates fire direction / position.

Subscribes: /flame_sensors, /ultrasonic
Publishes:  /fire_pose

TODO:
  - Estimate bearing from the three flame sensor readings
  - Add range from the ultrasonic reading
  - Publish the estimated fire pose
  - Define main() (it is the console_scripts entry point in setup.py)
"""
