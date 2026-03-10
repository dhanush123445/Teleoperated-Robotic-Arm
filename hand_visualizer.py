# File: hand_bridge/hand_bridge/hand_visualizer.py

import rclpy
from rclpy.node import Node
from visualization_msgs.msg import Marker
from geometry_msgs.msg import Point
import socket
import pickle

class HandVisualizer(Node):
    def __init__(self):
        super().__init__('hand_visualizer')
        self.publisher = self.create_publisher(Marker, 'hand_marker', 10)

        # TCP socket for receiving hand landmarks
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.sock.bind(('localhost', 6006))
        self.sock.listen(1)
        self.get_logger().info('Waiting for hand tracker...')
        self.conn, _ = self.sock.accept()
        self.get_logger().info('Hand tracker connected ✅')

        self.timer = self.create_timer(0.1, self.timer_callback)

    def timer_callback(self):
        try:
            data = self.conn.recv(4096)
            landmarks = pickle.loads(data)

            marker = Marker()
            marker.header.frame_id = 'world'
            marker.type = Marker.SPHERE_LIST
            marker.action = Marker.ADD
            marker.scale.x = 0.01
            marker.scale.y = 0.01
            marker.scale.z = 0.01
            marker.color.r = 0.0
            marker.color.g = 1.0
            marker.color.b = 1.0
            marker.color.a = 1.0

            marker.points = [Point(x=lm[0], y=lm[1], z=lm[2]) for lm in landmarks]
            self.publisher.publish(marker)

        except Exception as e:
            self.get_logger().warn(f"Failed to receive or publish: {e}")

def main(args=None):
    rclpy.init(args=args)
    node = HandVisualizer()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
