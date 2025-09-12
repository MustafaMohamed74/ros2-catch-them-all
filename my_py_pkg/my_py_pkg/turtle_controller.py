#!/usr/bin/env python3 

import rclpy 
from rclpy.node import Node

from geometry_msgs.msg import Twist
from turtlesim.msg import Pose 
from my_robot_interfaces.msg import TurtleArray
from my_robot_interfaces.srv import CatchTurtle

import math
from functools import partial
class TurttleControllerNode(Node):

    def __init__(self):
        super().__init__("turtle_controller")
        self.Twist_pub_ = self.create_publisher(Twist , "/turtle1/cmd_vel" , 10)
        self.create_subscription(Pose , "/turtle1/pose" , self.callback_my_turtle_pose , 10)
        self.create_subscription(TurtleArray , "alive_turtles" , self.callback_alive_turltes , 10)
        self.kill_client_ = self.create_client(CatchTurtle,"kill_turtle" )
        self.my_x ,self.my_y ,self.my_theta = 5.5,5.5,0
        # Proportional control gains
        self.k_linear = 5
        self.k_angular = 3.0

        # Max speed limits
        self.max_linear_speed = 7.0
        self.max_angular_speed = 7.0

        # Thresholds for stopping
        self.distance_threshold = 0.2
        self.angle_threshold = 0.1

        # Target initialized out of bounds
        self.target_y = 120
        self.target_x = 120
        self.k_linear, self.k_angular = 2.2,3.5
        self.turtle_to_find = ""
        self.create_timer(0.2 , self.timer_callback)
        self.get_logger().info("Controller Node Started .............")

    def kill_caughted_turtle(self , name : str ):
            while not self.kill_client_.wait_for_service(1.0):
                self.get_logger().warn("Waiting For service from spawn Turtle.......")

            request = CatchTurtle.Request()
            request.turtle_name  = name
            
            future_resp = self.kill_client_.call_async(request)
            future_resp.add_done_callback(partial(self.callback_kill_done , req = request))
   
    def callback_kill_done(self , future , req):
        responce = future.result()
        self.get_logger().info(f"turtle kill = {responce.success} ")

    def callback_alive_turltes(self , alive :TurtleArray):
        # if self.target_x <=11 and self.target_y <= 11: 
            for turtle in alive.turtles:
                turtle = turtle.split(",")
                # self.turtle_to_find = turtle[0]
                target_now_dis = math.sqrt((math.pow(self.target_x-self.my_x,2)) + (math.pow(self.target_y-self.my_y,2)))
                this_turtle_dis = math.sqrt((pow(float(turtle[1])-self.my_x,2)) + (pow(float(turtle[2])-self.my_y,2)))
                self.get_logger().info(f"{turtle[1]}-----{turtle[2]}")
                if target_now_dis >  this_turtle_dis : 
                    self.target_x = float(turtle[1])
                    self.target_y = float(turtle[2])
                    self.turtle_to_find = turtle[0]
                    self.get_logger().info(f"{self.turtle_to_find}")

        

    def callback_my_turtle_pose(self , my_pose:Pose):
        self.my_x ,self.my_y ,self.my_theta = my_pose.x , my_pose.y , my_pose.theta
        
        
    # def timer_callback(self):
    #     if self.target_x <=11 and self.target_y <= 11:
    #         msg = Twist()
    #         dx , dy = (self.target_x - self.my_x) , (self.target_y - self.my_y)
    #         distance = math.sqrt(dx*dx+dy*dy)
    #         angle_to_target = math.atan2(dy , dx)
    #         angle_error = angle_to_target - self.my_theta 
    #         linear_v = self.k_linear * distance 
    #         angular_v = self.k_angular * angle_error

    #         msg.linear.x = linear_v 
    #         msg.angular.z = angular_v 
            
    #         if (abs(self.target_x-self.my_x) <0.2) and (abs(self.target_y-self.my_y) <0.2):
    #             msg.angular.z = 0.0
    #             msg.linear.x = 0.0
    #             self.get_logger().debug("wsltt ..................")
    #             self.kill_caughted_turtle(self.turtle_to_find)
    #             self.target_x = 12 
    #             self.target_y = 12 

    #         self.get_logger().info(f"x = {self.my_x} , y= {self.my_y}")
    #         self.Twist_pub_.publish(msg)
    
    # def timer_callback(self):
    #     if self.target_x <= 11 and self.target_y <= 11:
    #         dx = self.target_x - self.my_x
    #         dy = self.target_y - self.my_y
    #         distance = math.hypot(dx, dy)
    #         angle_to_target = math.atan2(dy, dx)
    #         angle_error = angle_to_target - self.my_theta
    #         angle_error = math.atan2(math.sin(angle_error), math.cos(angle_error))  # Normalize

    #         msg = Twist()

    #         # Rotation-first strategy
    #         if abs(angle_error) > self.angle_threshold:
    #             msg.linear.x = 0.0
    #             msg.angular.z = max(-self.max_angular_speed,
    #                                 min(self.k_angular * angle_error, self.max_angular_speed))
    #         else:
    #             msg.linear.x = min(self.k_linear * distance, self.max_linear_speed)
    #             msg.angular.z = max(-self.max_angular_speed,
    #                                 min(self.k_angular * angle_error, self.max_angular_speed))

    #         # Stop if within goal threshold
    #         if distance < 0.2:
    #             msg.linear.x = 0.0
    #             msg.angular.z = 0.0
    #             self.get_logger().info(f"Reached target at ({self.my_x:.2f}, {self.my_y:.2f})")
    #             self.kill_caughted_turtle(self.turtle_to_find)
    #             self.target_x = 120
    #             self.target_y = 120

    #         self.get_logger().info(f"x = {self.my_x:.2f}, y = {self.my_y:.2f}, theta = {self.my_theta:.2f}")
    #         self.Twist_pub_.publish(msg)
    def timer_callback(self):
        if self.target_x <= 11 and self.target_y <= 11:
            dx = self.target_x - self.my_x
            dy = self.target_y - self.my_y
            distance = math.hypot(dx, dy)
            angle_to_target = math.atan2(dy, dx)
            angle_error = angle_to_target - self.my_theta
            angle_error = math.atan2(math.sin(angle_error), math.cos(angle_error))  # Normalize

            msg = Twist()

            # Simultaneous move and rotate
            linear_v = self.k_linear * distance
            angular_v = self.k_angular * angle_error

            # Clamp speeds
            linear_v = min(linear_v, self.max_linear_speed)
            angular_v = max(-self.max_angular_speed, min(angular_v, self.max_angular_speed))

            msg.linear.x = linear_v
            msg.angular.z = angular_v

            # Stop when close to target
            if distance < self.distance_threshold:
                msg.linear.x = 0.0
                msg.angular.z = 0.0
                self.get_logger().info(f"Reached target at ({self.my_x:.2f}, {self.my_y:.2f})")
                self.kill_caughted_turtle(self.turtle_to_find)
                self.target_x = 120
                self.target_y = 120

            self.get_logger().info(f"x = {self.my_x:.2f}, y = {self.my_y:.2f}, theta = {self.my_theta:.2f}")
            self.Twist_pub_.publish(msg)

def main(args = None):
    rclpy.init()
    node = TurttleControllerNode()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == "__main__":
    main()

