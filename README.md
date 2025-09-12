# ROS2 Catch Them All Project


This repository contains a ROS2 project with custom packages for robot bringup, Python nodes, and custom interfaces.  

## 📦 Project Structure

- **`my_py_pkg/`** → Python-based ROS2 nodes  
- **`my_robot_bringup/`** → Launch files and configuration to bring up the robot  
- **`my_robot_interfaces/`** → Custom ROS2 message/service definitions  

---

## 🚀 Getting Started

Follow the steps below to set up and run this project on your machine.  

### 1️⃣ Clone the repository
cd ~/ros2_ws/src
git clone https://github.com/MustafaMohamed74/ros2-chatch-them-all.git

### 2️⃣ Build the workspace
Go to the root of your workspace and build:
cd ~/ros2_ws
rosdep install --from-paths src --ignore-src -r -y
colcon build

### 3️⃣ Source the workspace
After building, source the setup file:
source install/setup.bash

👉 To make it permanent, add this line to your `~/.bashrc`:
echo "source ~/ros2_ws/install/setup.bash" >> ~/.bashrc

### 4️⃣ Launch the robot
Use the bringup package launch file:
ros2 launch my_robot_bringup catch_them_all.launch.py

This will start the robot system using the defined nodes and interfaces.  

---

## 🛠 Dependencies
- ROS2 (tested on **Humble** / **Foxy** / adjust based on your version)
- `colcon` build tools
- `rosdep`

Make sure you have ROS2 properly installed before proceeding.  

---

## 📖 Notes
- If you add or modify `.msg` or `.srv` files inside `my_robot_interfaces`, rebuild the workspace:
  colcon build --packages-select my_robot_interfaces
  source install/setup.bash
- You can extend this project by adding new nodes inside `my_py_pkg`.

---

## 👤 Author
Mustafa Mohamed


 
