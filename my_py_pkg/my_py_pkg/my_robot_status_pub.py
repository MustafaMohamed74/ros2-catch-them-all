#!/usr/bin/env python3 

import rclpy 
from rclpy.node import Node
from my_robot_interfaces.msg import RobotStatus

class RobotStatusPubNode(Node):

    def __init__(self):
        super().__init__("robot_status_pub")
        self.pub_ = self.create_publisher(RobotStatus , "robot_status" , 10)
        self.get_logger().info("Status Publisher Started......")
        self.create_timer(1.0 , self.Callback_status_publish)

    def Callback_status_publish(self):
        status = RobotStatus()
        status.is_motor_ready = False 
        status.debug_msg = "5555 Let's GOOOO" 
        status.temp_sensor_read = 37.5
        self.pub_.publish(status)
        

def main(args = None):
    rclpy.init()
    node = RobotStatusPubNode()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == "__main__":
    main()