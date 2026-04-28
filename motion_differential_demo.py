#!/usr/bin/env python3
"""Differential drive: wheel-based moves and dotted left/right tire paths."""

from __future__ import annotations

import math
import os

import matplotlib.pyplot as plt

import AuroraMR as amr

os.environ.setdefault("MPLBACKEND", "Agg")# input  key and value into the method setdefault 

params = amr.DifferentialParams(track_width=0.4, wheel_radius=0.08, max_wheel_speed=2.0)# asssigning values like the track_width,wheel_radius ,and max_wheel_speed into the variable params

#initializing method MOTTI0NSESSION as session
session = amr.MotionSession.create(
    amr.pose(0.0, 0.0, 0.0),
    amr.KinematicsModel.DIFFERENTIAL,
    dt=0.012,
    differential=params,
)


session.forward_wheels(1.2, 1.0) # move  1.2m forward with speed of 1.0 m/s
session.turn_right(math.pi / 3, 1.2)# turn right 60 deg CCW a angular speed of 1.2 m/s 
session.differential_drive_wheels(0.3, 1.2, duration=1.5)# different speed for the wheels with a duration 
session.forward(0.8, 0.5)# move  0.8m forward at speed of 0.5 m/s 

fig, ax = plt.subplots(figsize=(8, 8)) # size of interface for simulation 
amr.plot_motion(session, ax=ax, show=False)# live motion pattern on interface 
fig.savefig(os.path.join(os.path.dirname(__file__), "motion_differential_demo.png"), dpi=150)# name of file and path to save the file to 
print("Saved motion_differential_demo.png") # print the saved file 
