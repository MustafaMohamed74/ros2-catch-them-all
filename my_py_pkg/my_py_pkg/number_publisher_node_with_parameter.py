#!/usr/bin/env python3 
import rclpy 
from rclpy.node import Node
from example_interfaces.msg import Int64

class NumberPublisherParameterNode(Node):

    def __init__(self):
        super().__init__("number_publisher_parameter")
        self.publisher_ = self.create_publisher(Int64 , "number" , 10)
        self.declare_parameter("number_parameter" , 1)
        self.timer_ = self.create_timer(1.0, self.publish_number)
        self.get_logger().info("NumberPublisherNode Started .......")


    def publish_number(self):
        msg = Int64()
        msg.data = self.get_parameter("number_parameter").value
        self.publisher_.publish(msg)
    
def main(args = None):
    rclpy.init()
    node = NumberPublisherParameterNode()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == "__main__":
    main()