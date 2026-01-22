import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64
import tkinter as tk
from tkinter import ttk

class PandaController(Node):
    def __init__(self):
        super().__init__('panda_controller')
        
        # Create publishers for each joint
        self.joint_pubs = {}
        joint_names = ['joint1', 'joint2', 'joint3', 'joint4', 'joint5', 'joint6', 'joint7']
        for joint in joint_names:
            self.joint_pubs[joint] = self.create_publisher(Float64, f'/panda/{joint}/cmd_pos', 10)
        
        self.get_logger().info('Panda controller node initialized')

    def publish_joint_positions(self, positions):
        for i, joint in enumerate(self.joint_pubs.keys()):
            msg = Float64()
            msg.data = positions[i]
            self.joint_pubs[joint].publish(msg)
        self.get_logger().info(f'Published joint positions: {positions}')

class PandaControlGUI:
    def __init__(self, controller_node):
        self.controller_node = controller_node
        self.root = tk.Tk()
        self.root.title("Panda Joint Controller")
        
        self.joint_entries = []
        joint_names = ['Joint 1', 'Joint 2', 'Joint 3', 'Joint 4', 'Joint 5', 'Joint 6', 'Joint 7']
        
        for i, name in enumerate(joint_names):
            ttk.Label(self.root, text=name).grid(row=i, column=0, padx=10, pady=5)
            entry = ttk.Entry(self.root)
            entry.insert(0, "0.0")
            entry.grid(row=i, column=1, padx=10, pady=5)
            self.joint_entries.append(entry)
        
        self.publish_button = ttk.Button(self.root, text="Publish Positions", command=self.publish_positions)
        self.publish_button.grid(row=len(joint_names), column=0, columnspan=2, pady=10)
        
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
    
    def publish_positions(self):
        try:
            positions = [float(entry.get()) for entry in self.joint_entries]
            self.controller_node.publish_joint_positions(positions)
        except ValueError:
            self.controller_node.get_logger().error("Invalid joint position values")
    
    def run(self):
        self.root.mainloop()
    
    def on_closing(self):
        self.root.destroy()
        rclpy.shutdown()

def main(args=None):
    rclpy.init(args=args)
    node = PandaController()
    
    gui = PandaControlGUI(node)
    
    # Run GUI in main thread
    gui.run()
    
    node.destroy_node()

if __name__ == '__main__':
    main()