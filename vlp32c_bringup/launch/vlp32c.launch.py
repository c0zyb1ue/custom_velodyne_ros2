from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from ament_index_python.packages import get_package_share_directory
import os

def generate_launch_description():
    # Intrinsic calibration file for VLP-32C (laser corrections)
    calib_file = os.path.join(
        get_package_share_directory('vlp32c_bringup'),
        'config',
        'VLP32C.yaml'
    )

    # Extrinsic TF (map/base_link -> velodyne) from our calibration package
    extrinsic_tf = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(
                get_package_share_directory('vlp32c_calibration'),
                'launch',
                'extrinsic_tf.launch.py'
            )
        )
    )

    driver = Node(
        package='velodyne_driver',
        executable='velodyne_driver_node',
        name='velodyne_driver_node',
        output='screen',
        parameters=[{
            'frame_id': 'velodyne',
            'device_ip': '',   # set to your LiDAR IP if needed (e.g., '192.168.1.201')
            'port': 2368,
            # If supported by your driver version:
            # 'model': 'VLP32C',
            # 'rpm': 600.0,
        }],
    )

    pointcloud = Node(
        package='velodyne_pointcloud',
        executable='velodyne_transform_node',
        name='velodyne_transform_node',
        output='screen',
        parameters=[{
            'frame_id': 'velodyne',
            'calibration': calib_file,  # <-- this fixes your crash
        }],
        # Optional: remap if your topics differ; default is usually fine.
        # remappings=[('velodyne_packets', '/velodyne_packets'),
        #             ('velodyne_points', '/velodyne_points')],
    )

    return LaunchDescription([
        extrinsic_tf,
        driver,
        pointcloud,
    ])
