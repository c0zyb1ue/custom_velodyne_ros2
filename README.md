# VLP32C Lidar build pakage for ROS2 Humble 


This repository provides ROS2 (Humble) workspace setup for **Velodyne VLP-32C LiDAR** with:

- Official `ros-drivers/velodyne` as a Git submodule
- Custom bringup package
- Custom extrinsic calibration package(Not Complted)


---


# Directory Structure



This repository is designed to be cloned **inside a ROS2 workspace `src/` directory**.

Final structure should look like this:

```
~/Projects/ros2_ws/
├── src/
│   ├── custom_velodyne_ros2/
│   │   ├── velodyne/              (git submodule)
│   │   ├── vlp32c_bringup/
│   │   ├── vlp32c_calibration/
│   │   ├── README.md
│   │   └── .gitmodules
│   └── (other ROS2 packages...)
├── build/
├── install/
└── log/
```

This repository does **NOT** include:

- `build/`
- `install/`
- `log/`


---

# Setup



## 1. Create Workspace

```bash
mkdir -p ~/Projects/ros2_ws/src
cd ~/Projects/ros2_ws/src
```



## 2. Clone Repository

```bash
git clone https://github.com/<YOUR_USERNAME>/<YOUR_REPO>.git
cd custom_velodyne_ros2
```



## 3. Initialize Submodule

```bash
git submodule update --init --recursive
```



## 4. Install Dependencies

```bash
cd ~/Projects/ros2_ws
rosdep update
rosdep install --from-paths src --ignore-src -r -y
```



## 5. Build

```bash
colcon build --symlink-install
source install/setup.bash
```



---

# Extrinsic Calibration



Edit:

```
src/custom_velodyne_ros2/vlp32c_calibration/config/extrinsic.yaml
```

Example:

```yaml
parent_frame: "map"
child_frame: "velodyne"
xyz: [0.0, 0.0, 0.0]
rpy: [0.0, 0.0, 0.0]
```



Rebuild after modification:

```bash
colcon build --symlink-install
source install/setup.bash
```



---

# TF Structure



LiDAR-only test:

```
map → velodyne
```



Full robot integration:

```
map → odom → base_link → velodyne
```



---

# Notes

- ROS2: Humble
- LiDAR: VLP-32C
- `build/`, `install/`, `log/` are not included in this repository.
