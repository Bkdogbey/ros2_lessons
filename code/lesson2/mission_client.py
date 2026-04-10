"""Lesson 2 — Mission Service Client."""
import rclpy
from rclpy.node import Node
from std_srvs.srv import SetBool


class MissionClient(Node):
    def __init__(self):
        super().__init__('mission_client')
        self.client = self.create_client(SetBool, 'arm_drone')
        while not self.client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Waiting for mission service...')

    def send_request(self, arm: bool):
        request = SetBool.Request()
        request.data = arm
        future = self.client.call_async(request)
        rclpy.spin_until_future_complete(self, future)
        return future.result()


def main(args=None):
    rclpy.init(args=args)
    client = MissionClient()
    result = client.send_request(True)
    client.get_logger().info(f'Result: {result.message}')
    client.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
