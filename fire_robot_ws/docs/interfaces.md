# Interface contract (lock on Day 1)

## Serial line format
- Arduino -> PC : `f1,f2,f3,dist`
- PC -> Arduino : `pwmL,pwmR,pump`

## Topics
| Topic | Publisher | Subscriber | Message type |
|---|---|---|---|
| /flame_sensors | bridge_node / fake_sensor | fire_locator | TBD |
| /ultrasonic | bridge_node / fake_sensor | fire_locator, behavior_node | TBD |
| /fire_pose | fire_locator | behavior_node | TBD |
| /cmd_vel | behavior_node | bridge_node, odom_node | geometry_msgs/Twist |
| /pump_cmd | behavior_node | bridge_node | TBD |

## Pin map
TBD (Member 2 + Member 1) - must match the top of the Arduino file.
