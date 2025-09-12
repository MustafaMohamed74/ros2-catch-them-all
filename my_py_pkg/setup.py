from setuptools import find_packages, setup

package_name = 'my_py_pkg'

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
    maintainer='mustafa24-04',
    maintainer_email='mustafa24-04@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            "py_node = my_py_pkg.my_first_py_node : main",
            "robot_news_station = my_py_pkg.robot_news_publisher : main",
            "news_monitor = my_py_pkg.news_monitor : main",
            "number_publisher = my_py_pkg.number_publisher_node : main" , 
            "number_counter = my_py_pkg.number_counter : main" , 
            "add_two_ints_server_py = my_py_pkg.add_two_int_server: main", 
            "add_two_ints_client_py_no_oop = my_py_pkg.add_two_ints_client_no_oop: main",
            "add_two_ints_client_py_oop = my_py_pkg.add_two_ints_client_oop : main",
            "my_robot_status_pub = my_py_pkg.my_robot_status_pub : main" ,
            "battary_monitoring = my_py_pkg.battary : main" ,
            "led_panel = my_py_pkg.led_panel : main",
            "number_publisher_with_parameter = my_py_pkg.number_publisher_node_with_parameter : main",
            "turtle_control = my_py_pkg.turtle_controller : main",
            "turtle_spawner = my_py_pkg.turtle_spawner : main",
        ],
    },
)
