# Teleoperated Robotic Arm (ROS2 + MediaPipe)

## Overview

This project implements a vision-based teleoperation system that allows a user to control a simulated **UR5 robotic arm** using natural hand gestures captured through a webcam. Hand landmarks are detected using **MediaPipe**, streamed to **ROS2**, and converted into robot joint movements using **inverse kinematics and MoveIt motion planning**. The robotic arm motion is visualized in **RViz simulation**, enabling intuitive human–robot interaction without the need for gloves or markers.

## Features

* Real-time hand tracking using MediaPipe
* Gesture-based control of UR5 robotic arm
* Integration with ROS2 Humble
* Motion planning using MoveIt2
* Robot visualization in RViz
* Marker-less and low-cost teleoperation system

## System Architecture

1. Webcam captures the user's hand movements.
2. MediaPipe detects 21 hand landmarks in real time.
3. Hand landmark data is streamed to ROS2 nodes.
4. Inverse kinematics computes the joint angles for the UR5 arm.
5. MoveIt2 generates safe robot trajectories.
6. RViz visualizes the robot arm movement.

## Technologies Used

* ROS2 Humble
* MoveIt2
* MediaPipe
* Python 3.10
* OpenCV
* RViz2
* Ubuntu 22.04 (WSL2)

## Installation

### 1. Install ROS2 Humble

Follow the official ROS2 installation guide for Ubuntu 22.04.

### 2. Install Dependencies

```
sudo apt update
sudo apt install ros-humble-moveit
sudo apt install ros-humble-ur
sudo apt install python3-colcon-common-extensions
```

### 3. Clone the Repository

```
git clone <your-repository-link>
cd teleoperated-robotic-arm
```

### 4. Build the Workspace

```
colcon build
source install/setup.bash
```

## Running the Project

### Launch the ROS2 Simulation

```
ros2 launch teleop_ur5 demo.launch.py
```

### Start the Hand Tracking Script

```
python hand_tracker_sender.py --ports 5005 6006
```

### View the Robot in RViz

Once the nodes start running, RViz will display the UR5 robotic arm responding to hand gestures.

## Project Workflow

1. Capture hand motion through webcam.
2. Detect hand landmarks using MediaPipe.
3. Convert landmark positions into robot pose.
4. Solve inverse kinematics for UR5 joint angles.
5. Send commands to MoveIt controller.
6. Visualize robot motion in RViz.

## Results

* Real-time gesture-based control of robotic arm
* Smooth motion planning using MoveIt
* Low latency teleoperation

## Future Improvements

* Deploy on a real UR5 robotic arm
* Add gesture recognition for complex commands
* Improve latency and motion smoothness
* Add reinforcement learning for adaptive control

## Team

* Dhanush Gaja
* Sai Keerthana K
* M. Sravya
* Mahima A

## License

This project is intended for academic and research purposes.
