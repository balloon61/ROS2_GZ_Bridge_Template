import tkinter as tk
import subprocess
import os

def run_launch(config_type):
    config_file = f"/home/balloon/autonomy_ws/src/bridge/config/bridge_{config_type}.yaml"
    cmd = f". ~/autonomy_ws/install/setup.bash && ros2 launch bridge bridge.launch.py config_file:={config_file}"
    subprocess.Popen(["bash", "-c", cmd], cwd="/home/balloon/autonomy_ws")

def main():
    root = tk.Tk()
    root.title("ROS2 Launch GUI")

    tk.Button(root, text="Launch Drone Bridge", command=lambda: run_launch("drone")).pack()
    tk.Button(root, text="Launch Marine Bridge", command=lambda: run_launch("marine")).pack()
    tk.Button(root, text="Launch Mobile Robot Bridge", command=lambda: run_launch("mobile_robot")).pack()
    tk.Button(root, text="Launch Robot Arm Bridge", command=lambda: run_launch("robot_arm")).pack()

    root.mainloop()

if __name__ == "__main__":
    main()

