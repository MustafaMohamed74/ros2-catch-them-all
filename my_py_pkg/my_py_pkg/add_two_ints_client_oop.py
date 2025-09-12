# !/usr/bin/env python3 
import rclpy 
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts 
from functools import partial

class AddTwoIntsClientNode(Node):

    def __init__(self):
        super().__init__("add_to_ints_client_oop_py")

        self.get_logger().info("Add Two Ints Client Started .....")

        self.client_ = self.create_client(AddTwoInts , "add_two_ints")
        
    def add_two_ints(self , num1 : int , num2 : int):
        while not self.client_.wait_for_service(1.0):
            self.get_logger().warn("Waiting For service from oop client .......")

        request = AddTwoInts.Request()
        request.a ,request.b = num1 , num2  
        
        future_resp = self.client_.call_async(request)
        future_resp.add_done_callback(partial(self.Callback_done_add_two_ints , req = request))

    def Callback_done_add_two_ints(self ,future , req):
        responce = future.result()
        self.get_logger().info(f"{req.a} + {req.b} = {responce.sum}")


def main(args = None):
    rclpy.init()
    node = AddTwoIntsClientNode()
    node.add_two_ints(7,5)
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == "__main__":
    main()



























# class AddTwoIntsClientNode(Node):

#     def __init__(self):
#         super().__init__("add_to_ints_client_oop_py")

#         self.get_logger().info("Add Two Ints Client Started .....")

#         self.client_ = self.create_client(AddTwoInts , "add_two_ints")
        
#         while not self.client_.wait_for_service(1.0):
#             self.get_logger().warn("Waitin for the service from oop client ....")
        
#         request = AddTwoInts.Request()
#         request.a = 47
#         request.b = 85 

#         future_resp = self.client_.call_async(request)
#         rclpy.spin_until_future_complete(self , future_resp)

#         responce = future_resp.result()
#         self.get_logger().info(f"{request.a} + {request.b} = {responce.sum}")


       
  
# def main(args = None):
#     rclpy.init()
#     node = AddTwoIntsClientNode()
#     rclpy.spin_once(node)
#     rclpy.shutdown()

# if __name__ == "__main__":
#     main()


