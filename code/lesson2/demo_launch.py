"""Lesson 2 — Demo Launch File."""
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(
            package='ihuman_basics',
            executable='hello_pub',
            name='publisher_1',
            parameters=[{'drone_name': 'crazyflie_01'}],
            remappings=[('/lab_chat', '/drone_01/chat')],
        ),
        Node(
            package='ihuman_basics',
            executable='hello_sub',
            name='subscriber_1',
            remappings=[('/lab_chat', '/drone_01/chat')],
        ),
    ])
