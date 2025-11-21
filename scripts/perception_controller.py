#!/usr/bin/env python3

import numpy as np
import rclpy

from asl_tb3_lib.control import BaseHeadingController
from asl_tb3_lib.math_utils import wrap_angle
from asl_tb3_msgs.msg import TurtleBotControl, TurtleBotState

class PerceptionController(BaseHeadingController):

    image_detected = False

    def __init__(self):
        super().__init__()
        self.declare_parameter("kp", 2.0)
        self.declare_parameter("active", True)
        # self.sub = self.create_subscription(Bool, "/detector_bool", self.callback, 10)
        
    def compute_control_with_goal(self, state: TurtleBotState, goal: TurtleBotState):
        heading_error = wrap_angle(goal.theta - state.theta)
        # w = self.kp * heading_error
        control = TurtleBotControl()
        control.omega = 0.2 * self.active
        #control.omega = 0.2 * not (image_detected)
        return control

    @property
    def active(self) -> bool:
        return self.get_parameter("active").value

    @property
    def kp(self) -> float:
        return self.get_parameter("kp").value
    
    # def callback(self, msg: Bool):
    #     if msg.data == True:
    #         image_detected = True
    
if __name__ == "__main__":
    rclpy.init()
    perception_controller = PerceptionController()
    rclpy.spin(perception_controller)
    rclpy.shutdown()