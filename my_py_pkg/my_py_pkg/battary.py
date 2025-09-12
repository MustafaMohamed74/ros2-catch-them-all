#!/usr/bin/env python3 

import rclpy 
from rclpy.node import Node
from my_robot_interfaces.srv import SetLed

class BattaryNode(Node):

    def __init__(self):
        super().__init__("battary")
        self.battary_charge_ = 100
        self.seconds_ = 0 
        self.client_ = self.create_client(SetLed , "set_led")
        self.create_timer(1.0 , self.count_seconds)
        self.get_logger().info("Battary Monitoring Node Started ......")

    def count_seconds(self):
        self.seconds_ += 1
        self.get_logger().info(f"Second : {self.seconds_}")
        if self.seconds_ == 4 :
            self.battary_is_empty()
        elif  self.seconds_ == 10: 
           self.battary_is_full()

            
    def battary_is_empty(self):
            self.battary_charge_ = 0
            while not self.client_.wait_for_service(1.0):
                self.get_logger().info("Waiting for Service.......")
            Led_status =SetLed.Request() 
            Led_status.led_number = 4
            Led_status.state = "on"
            Future = self.client_.call_async(request=Led_status)
            Future.add_done_callback(self.get_responce)

    def battary_is_full(self):
            self.battary_charge_ = 100
            while not self.client_.wait_for_service(1.0):
                self.get_logger().info("Waiting for Service.......")
            Led_status =SetLed.Request() 
            Led_status.led_number = 3 
            Led_status.state = "off"
            Future = self.client_.call_async(request=Led_status)
            Future.add_done_callback(self.get_responce)
            self.seconds_ = 0 

    def get_responce(self , future ):
        responce = future.result()
        self.get_logger().info(f"Success = {responce.success}")
        

def main(args = None):
    rclpy.init()
    node = BattaryNode()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == "__main__":
    main()

