#!/usr/bin/env python3 
''' With OOP'''
'''Timer based Counter using ros'''
import rclpy 
from rclpy.node import Node

class MyNode(Node):

    def __init__(self):
        super().__init__("first_py_node")
        self.counter_ = 0 
        self.get_logger().info("Hello from first python node")
        self.create_timer(1.0 , self.timer_callback)
    
    def timer_callback(self):
        self.get_logger().info(f"counter = {self.counter_}")
        self.counter_ += 1

def main(args = None):
    rclpy.init()
    node = MyNode()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == "__main__":
    main()







''' With OOP'''
'''  Template for any python node '''
# import rclpy 
# from rclpy.node import Node

# class MyNode(Node):

#     def __init__(self):
#         super().__init__("first_py_node")
    
# def main(args = None):
#     rclpy.init()
#     node = MyNode()
#     rclpy.spin(node)
#     rclpy.shutdown()

# if __name__ == "__main__":
#     main()




''' Without OOP'''
# import rclpy 
# from rclpy.node import Node 


# def main(args=None):
#     rclpy.init(args=args)
#     node = Node("first_py_node")
#     node.get_logger().info("Hello from first python node")
#     rclpy.spin(node)
#     rclpy.shutdown()


# if __name__ == "__main__":
#     main()
