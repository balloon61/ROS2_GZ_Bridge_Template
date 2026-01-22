import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from std_msgs.msg import Float64, Bool

class BoatController(Node):
    def __init__(self):
        super().__init__('boat_controller')
        
        # Declare parameters
        self.declare_parameter('linear_gain', 100.0)
        self.declare_parameter('angular_gain', 50)
        
        self.linear_gain = self.get_parameter('linear_gain').value
        self.angular_gain = self.get_parameter('angular_gain').value
        
        # Create publishers
        self.left_thrust_pub = self.create_publisher(Float64, '/wamv/left/thruster/cmd_thrust', 10)
        self.right_thrust_pub = self.create_publisher(Float64, '/wamv/right/thruster/cmd_thrust', 10)
        self.left_pos_pub = self.create_publisher(Float64, '/wamv/left/thruster/cmd_pos', 10)
        self.right_pos_pub = self.create_publisher(Float64, '/wamv/right/thruster/cmd_pos', 10)
        self.left_deadband_pub = self.create_publisher(Bool, '/wamv/left/thruster/enable_deadband', 10)
        self.right_deadband_pub = self.create_publisher(Bool, '/wamv/right/thruster/enable_deadband', 10)
        
        # Create subscriber
        self.cmd_vel_sub = self.create_subscription(Twist, '/cmd_vel', self.cmd_vel_callback, 10)
        
        # Publish initial deadband enable
        deadband_msg = Bool()
        deadband_msg.data = True
        self.left_deadband_pub.publish(deadband_msg)
        self.right_deadband_pub.publish(deadband_msg)
        
        self.get_logger().info('Boat controller node initialized')

    def cmd_vel_callback(self, msg):
        left_thrust = Float64()
        right_thrust = Float64()
        left_pos = Float64()
        right_pos = Float64()
        
        # Simple differential drive-like control for boat thrusters
        left_thrust.data = self.linear_gain * msg.linear.x + self.angular_gain * msg.angular.z
        right_thrust.data = self.linear_gain * msg.linear.x - self.angular_gain * msg.angular.z
        
        # Assuming no rudder control for now, set positions to 0
        left_pos.data = 0.0
        right_pos.data = 0.0
        
        self.left_thrust_pub.publish(left_thrust)
        self.right_thrust_pub.publish(right_thrust)
        self.left_pos_pub.publish(left_pos)
        self.right_pos_pub.publish(right_pos)
        
        self.get_logger().debug(f'Published thrusts: left={left_thrust.data:.2f}, right={right_thrust.data:.2f}')

def main(args=None):
    rclpy.init(args=args)
    node = BoatController()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()