from setuptools import find_packages, setup

package_name = 'controller'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='balloon',
    maintainer_email='cpl20512@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'boat_teleop = controller.boat_teleop:main',
            'drone_control = controller.drone_control:main',
            'arm_control = controller.arm_control:main',
            'mobile_control = controller.mobile_control:main',
            'launch_gui = controller.gui:main',
        
        ],
    },
)
