from setuptools import setup

package_name = 'hand_bridge_py'

setup(
    name='hand_bridge',  # This is the ROS 2 package name
    version='0.0.0',
    packages=[package_name],
    data_files=[
        ('share/hand_bridge', ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='sravya_matta',
    maintainer_email='sravya@example.com',
    description='Receives hand tracking data and sends joint commands',
    license='MIT',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'hand_receiver = hand_bridge_py.hand_receiver_node:main',
            'hand_visualizer = hand_bridge_py.hand_visualizer:main',


        ],
    },
)
