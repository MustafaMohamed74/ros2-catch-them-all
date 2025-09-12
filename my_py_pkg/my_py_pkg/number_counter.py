#!/usr/bin/env python3 

import rclpy 
from rclpy.node import Node
from example_interfaces.msg import Int64
from example_interfaces.srv import SetBool

class NumberCounterNode(Node):

    def __init__(self):
        super().__init__("number_counter")
        self.counter_ = 0

        self.create_subscription(Int64 ,"number" , self.number_counter_callback , 10)
        self.publisher_ = self.create_publisher(Int64 , "number_count", 10)

        self.server_ = self.create_service(SetBool , "reset_counter" , self.Callback_reset_counter)
        self.get_logger().info("NumberCounterNode Node Started ........")

        
    def number_counter_callback(self , recived_msg : Int64):
        self.counter_ += recived_msg.data 
        new_msg = Int64()
        new_msg.data = self.counter_
        self.get_logger().info(f"Data recieved : {recived_msg.data}")
        self.get_logger().info(f"New msg = {new_msg.data}")
        self.publisher_.publish(new_msg)

    def Callback_reset_counter(self , request_data : SetBool.Request ,responce : SetBool.Response):
       
        responce.success , responce.message  = False , "Counter can't be reset"

        if request_data.data == True :
            self.counter_ = 0 
            responce.success = True
            responce.message = "Counter reseted successfully"
            self.get_logger().info("Counter = 0 now ...")

        return responce
        



def main(args = None):
    rclpy.init()
    node = NumberCounterNode()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == "__main__":
    main()