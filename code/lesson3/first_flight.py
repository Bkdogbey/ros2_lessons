"""Lesson 3 — First Flight with Crazyflie."""
import rclpy
import time
from rclpy.node import Node
from crazyflie_interfaces.srv import Takeoff, Land
from geometry_msgs.msg import PoseStamped


class FirstFlight(Node):
    def __init__(self):
        super().__init__('first_flight')
        self.takeoff_client = self.create_client(Takeoff, '/cf1/takeoff')
        self.land_client = self.create_client(Land, '/cf1/land')
        self.position = None
        self.create_subscription(PoseStamped, '/cf1/pose', self.pose_callback, 10)

    def pose_callback(self, msg):
        p = msg.pose.position
        self.position = (p.x, p.y, p.z)

    def call_service(self, client, request):
        while not client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Waiting for service...')
        future = client.call_async(request)
        rclpy.spin_until_future_complete(self, future)
        return future.result()

    def fly(self):
        self.get_logger().info('=== TAKEOFF ===')
        req = Takeoff.Request()
        req.height = 0.5
        req.duration.sec = 3
        self.call_service(self.takeoff_client, req)
        time.sleep(4)

        self.get_logger().info(f'Hovering at: {self.position}')
        time.sleep(3)

        self.get_logger().info('=== LANDING ===')
        req = Land.Request()
        req.height = 0.0
        req.duration.sec = 3
        self.call_service(self.land_client, req)
        time.sleep(4)
        self.get_logger().info('Flight complete!')


def main(args=None):
    rclpy.init(args=args)
    node = FirstFlight()
    node.fly()
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
