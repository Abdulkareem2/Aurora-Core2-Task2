#!/usr/bin/env python3
"""Legacy alias: use :class:`AckermannParams` and :attr:`KinematicsModel.ACKERMANN` instead."""

from __future__ import annotations # import the variable annotation from module future 

import math # import math module 
import os # import the module os 

import matplotlib.pyplot as plt #import the module matplotlib.pyplot as plt 

import AuroraMR as amr # import AuroraMR module as amr 

os.environ.setdefault("MPLBACKEND", "Agg") #

#initializing method Bicycleparams  as params
params = amr.BicycleParams(
    wheelbase=0.55,
    rear_track_width=0.36,
    max_steering_angle=0.5,
    max_speed=1.0,
)
#initializing method MOTTI0NSESSION as session
session = amr.MotionSession.create(
    amr.pose(0.0, 0.0, 0.0),
    amr.KinematicsModel.BICYCLE,
    dt=0.02,
    bicycle=params,
)

session.forward(2.0, 0.6) #telling it to move to distance of 2.0m at a spped of 0.6 m/s 
session.turn_left(math.radians(40), 0.8) # turning left to angle 40 rad at an angular speed of 0.8 m/s
session.forward(1.5, 0.5) #after turning move a distnce of 1.5m at a speed of 0.5 m/s

fig, ax = plt.subplots(figsize=(8, 8)) # the variable "fig , ax" contains the size of the interface
amr.plot_motion(session, ax=ax, show=False) # display the motion on the interface 
fig.savefig(os.path.join(os.path.dirname(__file__), "motion_bicycle_demo.png"), dpi=150) # svaing the file and where to save it to with the file name and directory
print("Saved motion_bicycle_demo.png (BicycleParams → Ackermann four-wheel)") # to print  the saved file 
