#!/usr/bin/env python3 

import rclpy 
from rclpy.node import Node
from turtlesim.srv import Spawn , Kill
from my_robot_interfaces.msg import TurtleArray
from my_robot_interfaces.srv import CatchTurtle
from functools import partial
from random import randint

class TurtleSpawnerNode(Node):

    def __init__(self):
        super().__init__("turtle_spawner")
        self.counter_ = 0 
        self.turtles_list =TurtleArray()

        self.spawn_client_ = self.create_client(Spawn , "spawn")
        self.kill_client_ = self.create_client(Kill , "kill")
        self.turtles_list_pub = self.create_publisher(TurtleArray , "alive_turtles" , 10)
        self.create_service(CatchTurtle , "kill_turtle" , self.Callback_kill_turtle)
        self.get_logger().info("Turtle Spawner Node Started..............")
        self.create_timer(0.1 , self.pub_alives_callback)
        self.create_timer(1.0, self.timer_spawn_callback)
        # self.spawn_new_turtle(f"hmada{self.counter_}",3.6,1.0,float(randint(0,50)))
    
    def Callback_kill_turtle(self , request:CatchTurtle.Request , responce:CatchTurtle.Response):
        to_kill =request.turtle_name
        responce.success = False
        for turtle in self.turtles_list.turtles:
            turtle_info = turtle.split(",")
            if turtle_info[0] == to_kill :
                self.kill_turtle(to_kill)
                self.turtles_list.turtles.remove(turtle)
                responce.success=True
        return responce
    
    def pub_alives_callback(self):
        msg =self.turtles_list
        self.turtles_list_pub.publish(msg)
        
    def timer_spawn_callback(self):
        self.spawn_new_turtle(f"hmada{self.counter_}",float(randint(0,10)),float(randint(0,10)),float(randint(0,50)))
        self.counter_+=1

    def spawn_new_turtle(self , name : str , x:float  , y:float , theta:float):
            while not self.spawn_client_.wait_for_service(1.0):
                self.get_logger().warn("Waiting For service from Turtle.......")

            request = Spawn.Request()
            request.name,request.x ,request.y ,request.theta = name , x, y , theta
            
            
            future_resp = self.spawn_client_.call_async(request)
            turtle = f"hmada{self.counter_},{x},{y},{theta}"
            self.turtles_list.turtles.append(turtle)
            future_resp.add_done_callback(partial(self.callback_spawn_done , req = request))
            

    def callback_spawn_done(self , future , req):
        responce = future.result()
        self.get_logger().info(f"turtle spawned ..")

    def kill_turtle(self , name : str ):
            while not self.kill_client_.wait_for_service(1.0):
                self.get_logger().warn("Waiting For service from Turtle.......")

            request = Kill.Request()
            request.name = name
            
            
            future_resp = self.kill_client_.call_async(request)
            future_resp.add_done_callback(partial(self.callback_spawn_done , req = request))
            

    def callback_kill_done(self , future ):

        self.get_logger().info(f"turtle killed ..")

def main(args = None):
    rclpy.init()
    node = TurtleSpawnerNode()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == "__main__":
    main()
