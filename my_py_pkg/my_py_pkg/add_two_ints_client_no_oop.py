#!/usr/bin/env python3 

import rclpy 
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts 

def main(args = None):
    rclpy.init()

    node = Node("add_to_ints_client_no_oop")
    node.get_logger().info("Add Two Ints Client Started .....")

    client = node.create_client(AddTwoInts , "add_two_ints" )
    while not client.wait_for_service(1.0):
        node.get_logger().warn("waiting for the service..........")

    request = AddTwoInts.Request()
    request.a = 10 
    request.b = 20 
    
    future = client.call_async(request=request)    #its async to avoid blocking 
    rclpy.spin_until_future_complete(node , future)

    responce = future.result()
    node.get_logger().info(f"{request.a} + {request.b} = {responce.sum}")

    # rclpy.spin(node)
    rclpy.shutdown()

if __name__ == "__main__":
    main()

