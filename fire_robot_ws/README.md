# Fire robot

## Folders
    firmware/fire_robot_firmware/   Arduino code            (Member 1, 2)
    src/fire_robot/fire_robot/      ROS 2 nodes (python)    one file per node
    src/fire_robot/launch/          sim_launch.xml, real_launch.xml   (Member 6)
    docs/                           plan, topic list, wiring photo

## Who writes which file
    bridge_node.py     Member 1
    fire_locator.py    Member 3
    behavior_node.py   Member 4
    fake_sensor.py     Member 5
    odom_node.py       Member 5 (optional)
    launch/*.xml       Member 6

## Build and run
    colcon build --symlink-install
    source install/setup.bash
    ros2 run fire_robot fake_sensor        # run one node alone
    ros2 launch fire_robot sim_launch.xml  # run everything (no Arduino)

After adding a new node file, add one line for it in setup.py (entry_points).
