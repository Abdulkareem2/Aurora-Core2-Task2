#!/usr/bin/env python3
"""Mecanum X-config: omnidirectional motion and four wheel traces (FL, FR, RL, RR)."""

from __future__ import annotations #importing annotation from future module

import math # import math module
import os # importing os module 

import matplotlib.pyplot as plt # import module matplotlib.pylot and rename as plt

import AuroraMR as amr #import AuroraMR and rename as amr

os.environ.setdefault("MPLBACKEND", "Agg") # input the key and value  "MPLBACKEND and AGG " attributes into the method setdefault

params = amr.MecanumParams(half_length_y=0.28, half_width_x=0.22, max_wheel_speed=2.5)# Allocating the attributes  half_length, half_width,and max_wheel_speed into the variable called params

#initializing method MOTTI0NSESSION as session
session = amr.MotionSession.create(

    amr.pose(0.0, 0.0, 0.0), # initial position for the mecanum
    amr.KinematicsModel.MECANUM, 
    dt=0.015,
    mecanum=params,
)

session.forward(1.0, 0.7)  # moving forward with distance of 1.0m and speed of 0.7m/s
session.strafe_right(0.8, 0.6)  #strafe_right to distance of 0.8m and speed of 0.6m/s
# we can aslo add or make the mecanum to strafe_left also
session.turn_left(math.pi / 3, 1.0)  # turn left to angle of 60 and speed of 1.0m
session.mecanum_drive_wheels(0.5, -0.2, 0.0, 0.8, duration=1.0)  # velocities for each wheel with front_left (0.5),front_right(-0.2),rear_left(0.0),rear_right(0.8)

goal = amr.pose(1.5, 0.5, math.pi / 6)  # the variable goal having x-axis,y-axis direction and angle of rotation 30
session.drive_to_pose(goal, linear_speed=0.6, angular_speed=1.0, position_tol=0.1, angle_tol=0.12)  # moving it to givng position with linear_speed(0.6),angular_speed(1.0)

fig, ax = plt.subplots(figsize=(8, 8))  # the variable "fig , ax" has the values for the size of the interface ,x-axis(8) y-axis(8)
amr.plot_motion(session, ax=ax, show=False)  # to show the motion  and style of the mecanum on the interface
fig.savefig(os.path.join(os.path.dirname(__file__), "motion_mecanum_demo.png"), dpi=150) # choosing where and path to save it to 
print("Saved motion_mecanum_demo.png") # printing the saved file 
