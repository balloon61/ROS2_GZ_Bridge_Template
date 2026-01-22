import launch
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, LogInfo
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare

def generate_launch_description():
    return LaunchDescription([
        # Declare the launch argument for the config file path
        DeclareLaunchArgument(
            'config_file', 
            default_value=PathJoinSubstitution([
                FindPackageShare('bridge'),
                'config',
                'bridge_mobile_robot.yaml' # Select the appropriate config file
            ])),

        # Launch the ros_gz_bridge node with the parameterized config file
        Node(
            package='ros_gz_bridge',
            executable='parameter_bridge',
            name='parameter_bridge',
            output='screen',
            parameters=[{'config_file': LaunchConfiguration('config_file')}],
        ),
    ])