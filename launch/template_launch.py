from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        # Start the C++ Publisher
        Node(
            package='ros2_fundamentals_examples',
            executable='minimal_cpp_publisher',
            name='publisher_node'
        ),
        # Start the C++ Subscriber
        Node(
            package='ros2_fundamentals_examples',
            executable='minimal_cpp_subscriber',
            name='subscriber_node',
            output='screen' # This ensures you see the "I heard" logs in the terminal
        )
    ])