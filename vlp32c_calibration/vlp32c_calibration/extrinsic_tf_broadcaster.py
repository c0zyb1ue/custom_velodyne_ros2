import math
import yaml
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import TransformStamped
from tf2_ros.static_transform_broadcaster import StaticTransformBroadcaster
from ament_index_python.packages import get_package_share_directory
import os

def rpy_to_quat(roll, pitch, yaw):
    cr = math.cos(roll * 0.5); sr = math.sin(roll * 0.5)
    cp = math.cos(pitch * 0.5); sp = math.sin(pitch * 0.5)
    cy = math.cos(yaw * 0.5); sy = math.sin(yaw * 0.5)

    qx = sr * cp * cy - cr * sp * sy
    qy = cr * sp * cy + sr * cp * sy
    qz = cr * cp * sy - sr * sp * cy
    qw = cr * cp * cy + sr * sp * sy
    return qx, qy, qz, qw

class ExtrinsicTFBroadcaster(Node):
    def __init__(self):
        super().__init__('vlp32c_extrinsic_tf_broadcaster')
        self.declare_parameter('extrinsic_yaml', '')

        yaml_path = self.get_parameter('extrinsic_yaml').get_parameter_value().string_value
        if not yaml_path:
            yaml_path = os.path.join(
                get_package_share_directory('vlp32c_calibration'),
                'config',
                'extrinsic.yaml'
            )

        with open(yaml_path, 'r') as f:
            cfg = yaml.safe_load(f)

        parent = cfg.get('parent_frame', 'map')
        child = cfg.get('child_frame', 'velodyne')
        xyz = cfg.get('xyz', [0.0, 0.0, 0.0])
        rpy = cfg.get('rpy', [0.0, 0.0, 0.0])

        t = TransformStamped()
        t.header.stamp = self.get_clock().now().to_msg()
        t.header.frame_id = parent
        t.child_frame_id = child
        t.transform.translation.x = float(xyz[0])
        t.transform.translation.y = float(xyz[1])
        t.transform.translation.z = float(xyz[2])

        roll, pitch, yaw = float(rpy[0]), float(rpy[1]), float(rpy[2])
        qx, qy, qz, qw = rpy_to_quat(roll, pitch, yaw)
        t.transform.rotation.x = qx
        t.transform.rotation.y = qy
        t.transform.rotation.z = qz
        t.transform.rotation.w = qw

        self.broadcaster = StaticTransformBroadcaster(self)
        self.broadcaster.sendTransform(t)

        self.get_logger().info(f"Published static TF: {parent} -> {child} from {yaml_path}")

def main():
    rclpy.init()
    node = ExtrinsicTFBroadcaster()
    rclpy.spin(node)

if __name__ == '__main__':
    main()
