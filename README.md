# ROS2_GZ_Bridge_Template

# Autonomy Workspace

This ROS2 workspace implements autonomous robotics capabilities with simulation integration using Gazebo. It includes packages for bridging ROS2 and Gazebo topics, controlling robots, and processing point clouds.

## Installation Guide

### Install ROS2 Humble

Please follow the offical website:
https://docs.ros.org/en/humble/Installation/Ubuntu-Install-Debs.html

### Install associate package
```
sudo apt install ros-humble-ros-gz-bridge ros-humble-pcl-ros ros-humble-cv-bridge python3-tk
```
### Setup
In your .bashrc file  
```
source /opt/ros/humble/setup.bash 
```

### Build the package

```
mkdir -p ~/autonomy_ws/src
unzip autonomy_dev.zip -d ~/autonomy_ws/src

cd ~/autonomy_ws

colcon build --symlink-install
```

### Run the package
Utilizing the Bridge Package
The Bridge Package provides ROS-Gazebo bridges for various robots, enabling bidirectional communication between ROS2 and Gazebo simulations.

Launching the Bridge
To launch the bridge for a specific robot, use the provided launch file with the appropriate config file:

```
ros2 launch bridge bridge.launch.py 
```

Inside the bridge.launch.py file replace bridge_mobile_robot.yaml with the desired config file (e.g., bridge_marine.yaml for boat, bridge_drone.yaml for drone, bridge_panda.yaml for panda arm).

Available Configs
Tugbot (Mobile Robot): Bridges cmd_vel, camera images, lidar point clouds, odometry, tf, and joint states.
Boat (Marine): Bridges thruster commands, angular velocities, ocean current, and camera.
Drone (X4): Bridges cmd_vel, odometry, pose, camera, and tf.
Panda Arm: Bridges joint states, joint position commands, pose, and tf.
Example Usage
After launching the bridge, you can control the robot using ROS2 topics. For example, to publish velocity commands to the tugbot:


```
ros2 topic pub /cmd_vel geometry_msgs/msg/Twist "{linear: {x: 1.0, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 0.0}}"
```

Utilizing the Controller Package
The Controller Package contains nodes for teleoperation and control of robots.

Boat Controller
Run the boat controller node to control the marine vehicle:

```
ros2 run controller boat_teleop
```

This node subscribes to /cmd_vel and publishes to thruster command topics.

Panda Arm Controller
Run the panda arm controller with GUI:
```
ros2 run controller arm_control
```

This launches a Tkinter GUI where you can input joint positions and publish them to the panda arm joints.

Teleoperation
Use standard ROS2 teleop tools, such as teleop_twist_keyboard, to control robots via keyboard:



```
ros2 run teleop_twist_keyboard teleop_twist_keyboard
```


### Build & Run Workflows
Build Specific Package: colcon build --packages-select <package>
Launch Bridge: ros2 launch bridge bridge.launch.py config_file:=path/to/config.yaml
Debug: Use ros2 topic echo /topic_name to check topics, and RCLCPP_INFO for logging in nodes.
Dependencies
ROS2 Humble
Gazebo (via ros_gz_bridge)
PCL (for point cloud processing)
OpenCV (for vision tasks)
Tkinter (for GUI in controller)
For more details, refer to the individual package READMEs or the copilot instructions in .github/copilot-instructions.md. `
