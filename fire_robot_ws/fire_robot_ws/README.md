# fire_robot_ws

Fire-fighting robot: Arduino firmware + ROS 2 (Python). See `docs/` for the project plan and interface contract.

## Layout
    firmware/fire_robot_firmware/   Arduino sketch                      (Member 1, 2)
    hardware/                       wiring notes, pin map, calibration  (Member 2, 6)
    docs/                           plan PDF, interfaces.md, report     (all)
    src/fire_robot_bridge/          bridge_node                         (Member 1)
    src/fire_robot_perception/      fire_locator                        (Member 3)
    src/fire_robot_behavior/        behavior_node                       (Member 4)
    src/fire_robot_sim/             fake_sensor, odom_node              (Member 5)
    src/fire_robot_bringup/         launch, params, test scenarios      (Member 6)

## Build
    colcon build --symlink-install
    source install/setup.bash

## Day 1
1. Fix the pin map in the Arduino file and in docs/interfaces.md
2. Lock the five topic names and their message types
3. Confirm the serial line format
