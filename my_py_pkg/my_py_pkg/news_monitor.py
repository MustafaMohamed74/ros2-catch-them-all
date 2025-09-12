#!/usr/bin/env python3 

import rclpy 
from rclpy.node import Node
from example_interfaces.msg import String

class NewsMonitor(Node):

    def __init__(self):
        super().__init__("news_monitor_subscriber")
        self.create_subscription(String ,"robot_news" , self.robot_news_callback , 10)
        self.get_logger().info("NewsMonitor Node Started ........")

        
    def robot_news_callback(self , recived_msg : String):
        self.get_logger().info(recived_msg.data)

def main(args = None):
    rclpy.init()
    node = NewsMonitor()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == "__main__":
    main()