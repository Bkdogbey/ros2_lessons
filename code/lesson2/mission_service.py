"""Lesson 2 — Mission Service Server."""
import rclpy
from rclpy.node import Node
from std_srvs.srv import SetBool


class MissionService(Node):
    def __init__(self):
        super().__init__('mission_service')
        self.srv = self.create_service(SetBool, 'arm_drone', self.arm_callback)
        self.get_logger().info('Mission service ready!')

    def arm_callback(self, request, response):
        if request.data:
            response.success = True
            response.message = 'Drone ARMED and ready for takeoff!'
            self.get_logger().info('Drone armed!')
        else:
            response.success = True
            response.message = 'Drone DISARMED. Safe to approach.'
            self.get_logger().info('Drone disarmed.')
        return response


def main(args=None):
    rclpy.init(args=args)
    node = MissionService()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
