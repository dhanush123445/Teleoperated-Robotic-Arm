import rclpy
from rclpy.node import Node
from trajectory_msgs.msg import JointTrajectory, JointTrajectoryPoint
import socket
import pickle

class HandBridgeNode(Node):
    def __init__(self):
        super().__init__('hand_bridge_node')

        # Publisher to MoveIt's trajectory controller
        self.publisher_ = self.create_publisher(
            JointTrajectory,
            '/joint_trajectory_controller/joint_trajectory',  # ✅ CORRECT for ur5 MoveIt config
            10
        )

        # TCP socket server
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.sock.bind(('localhost', 5005))
        self.sock.listen(1)
        self.get_logger().info('🤝 Waiting for hand tracking connection...')
        self.conn, _ = self.sock.accept()
        self.get_logger().info('✅ Connection established!')

        # Timer to receive and send
        self.timer = self.create_timer(0.1, self.timer_callback)

    def timer_callback(self):
        try:
            data = self.conn.recv(4096)
            landmarks = pickle.loads(data)

            # ⚠️ Scale hand Y-coordinates (0 to 1) into joint angles (-1.5 to 1.5)
            positions = [1.5 * (lm[1] - 0.5) for lm in landmarks[:6]]

            msg = JointTrajectory()
            msg.joint_names = [
                'shoulder_pan_joint',
                'shoulder_lift_joint',
                'elbow_joint',
                'wrist_1_joint',
                'wrist_2_joint',
                'wrist_3_joint',
            ]
            point = JointTrajectoryPoint()
            point.positions = positions + [0.0] * (6 - len(positions))  # pad if needed
            point.time_from_start.sec = 1
            msg.points.append(point)

            self.publisher_.publish(msg)
            self.get_logger().info(f"📡 Sent joints: {point.positions}")

        except Exception as e:
            self.get_logger().warn(f"⚠️ Could not receive or publish: {e}")

def main(args=None):
    rclpy.init(args=args)
    node = HandBridgeNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
