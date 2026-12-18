"""odom_node  --  owner: Member 5

Tracks robot motion from commanded velocities (terminal output, no RViz).

Subscribes: /cmd_vel
Publishes:  (odometry topic, TBD)

TODO:
  - Integrate cmd_vel into x, y, theta
  - Print / publish the pose
  - Define main() (it is the console_scripts entry point in setup.py)
"""
