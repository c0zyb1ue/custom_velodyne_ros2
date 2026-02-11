from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory
import os

def generate_launch_description():
    default_yaml = os.path.join(
        get_package_share_directory('vlp32c_calibration'),
        'config',
        'extrinsic.yaml'
    )

    return LaunchDescription([
        DeclareLaunchArgument(
            'extrinsic_yaml',
            default_value=default_yaml,
            description='Path to extrinsic.yaml'
        ),

        Node(
            package='vlp32c_calibration',
            executable='extrinsic_tf_broadcaster',
            output='screen',
            parameters=[{
                'extrinsic_yaml': LaunchConfiguration('extrinsic_yaml')
            }],
        ),
    ])
