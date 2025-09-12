#!/usr/bin/env python3 

import rclpy 
from rclpy.node import Node
from my_robot_interfaces.srv import SetLed 
from my_robot_interfaces.msg import LedPanel

class LedPanelNode(Node):
    def __init__(self):
        super().__init__("Led_panel")
        self.LEDs_ = LedPanel()
        self.declare_parameter("led_panel_state" , [True , False , False])
        self.LEDs_.led_panel_state = self.get_parameter("led_panel_state").get_parameter_value().bool_array_value
        print(self.LEDs_.led_panel_state)
        self.create_service(SetLed,"set_led" , self.Callback_set_leds)
        self.pub_ = self.create_publisher(LedPanel , "led_panel_state" ,10)
        self.create_timer(1.0 ,self.led_panel_state_pub )
        self.get_logger().info("Led Panel Node Started ........")

    def led_panel_state_pub(self):
        self.pub_.publish(self.LEDs_)

    def Callback_set_leds(self,requst:SetLed.Request,responce:SetLed.Response):
        if requst.state not in ["on" , "off"] or (requst.led_number <=0 or requst.led_number >3): 
            responce.success = False 
            return responce
        if requst.state == "on":
            self.LEDs_.led_panel_state[int(requst.led_number-1)] = True
            responce.success = True
        elif requst.state == "off":
            self.LEDs_.led_panel_state[int(requst.led_number-1)] = False
            responce.success = True
        self.get_logger().info(f"Led1 = {int(self.LEDs_.led_panel_state[0])} , Led2 = {int(self.LEDs_.led_panel_state[1])} , Led3 = {int(self.LEDs_.led_panel_state[2])}")
        return responce
    
def main(args = None):
    rclpy.init()
    node = LedPanelNode()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == "__main__":
    main()
