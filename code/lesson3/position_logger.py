"""Lesson 3 — Position Logger Node."""
import rclpy
import csv
import time
from rclpy.node import Node
from geometry_msgs.msg import PoseStamped


class PositionLogger(Node):
    def __init__(self):
        super().__init__('position_logger')
        self.declare_parameter('output_file', 'flight_log.csv')
        filename = self.get_parameter('output_file').value

        self.csv_file = open(filename, 'w', newline='')
        self.writer = csv.writer(self.csv_file)
        self.writer.writerow(['time', 'x', 'y', 'z'])
        self.start_time = time.time()

        self.create_subscription(PoseStamped, '/cf1/pose', self.pose_callback, 10)
        self.get_logger().info(f'Logging to {filename}')

    def pose_callback(self, msg):
        t = time.time() - self.start_time
        p = msg.pose.position
        self.writer.writerow([f'{t:.3f}', f'{p.x:.4f}', f'{p.y:.4f}', f'{p.z:.4f}'])

    def destroy_node(self):
        self.csv_file.close()
        self.get_logger().info('Log file saved.')
        super().destroy_node()


def main(args=None):
    rclpy.init(args=args)
    node = PositionLogger()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
