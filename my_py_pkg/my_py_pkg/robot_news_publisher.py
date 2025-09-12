#!/usr/bin/env python3 
import rclpy 
from rclpy.node import Node
from example_interfaces.msg import String

class RobotNewsPublisherNode(Node):

    def __init__(self):
        super().__init__("robot_news_publisher")
        self.publisher_ = self.create_publisher(String , "robot_news" , 10)
        self.declare_parameter("robot_name" , "walle")
        self.robot_name_ = self.get_parameter("robot_name").value
        self.timer_ = self.create_timer(1.0, self.publish_robot_news)
        self.get_logger().info("RobotNewsPublisherNode Started .......")


    def publish_robot_news(self):
        msg = String()
        msg.data = f"Hello from {self.robot_name_}"
        self.publisher_.publish(msg)
    
def main(args = None):
    rclpy.init()
    node = RobotNewsPublisherNode()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == "__main__":
    main()