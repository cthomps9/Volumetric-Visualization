# -*- coding: utf-8 -*-
"""
Notes about the code:
This script loads a 4D TIFF stack (time points × slices × height × width) using tifffile and visualizes it as a 3D volume over time using mayavi.
It defines an animation function simple_animate that iterates through all time points, clears the previous frame, creates a scalar field from the current time point,
and renders it as a volume. The colormap is set to 'hot', and the camera view is customized. The animation runs once (but could be repeated), printing the current time 
point during the loop. Finally, the animation is executed with mlab.show().

@author: thompson.3962

"""
import numpy as np
import tifffile
from mayavi import mlab
import time
import tifffile
from mayavi import mlab

# Load the TIFF stack once
tif_stack_path = r"E:\Flower Bloom\20252101\EXP 1\488nm\Results\hyperstack.tif"
tif_stack = tifffile.imread(tif_stack_path)
time_points, num_slices, height, width = tif_stack.shape
mlab.figure(size=(1000, 1000), bgcolor=(0, 0, 0))
@mlab.animate(delay=500)
def simple_animate():
    for _ in range(1):  # Outer loop to repeat the animation 10 times
        for i in range(time_points):
            mlab.clf()
            data = tif_stack[i]  # Use the loop variable to index time points
            src = mlab.pipeline.scalar_field(data)
            print(f"Animating time point: {i}")
            mlab.pipeline.volume(src)
            volume = mlab.pipeline.volume(src)
            # Set the colormap to 'hot'
            volume.module_manager.scalar_lut_manager.lut_mode = 'hot'
            # Apply a threshold to filter out background noise
            #volume.module_manager.scalar_lut_manager.data_range = (data.min(), data.max() * 0.8)
            # Set the view to zoom in
            mlab.view(distance=10000, focalpoint=(832, 832, 2), elevation=90, azimuth=2)
            #mlab.view(distance=2, focalpoint=(width/2, height/2, num_slices/2), elevation=90, azimuth=0)
            yield

anim = simple_animate()
mlab.show()
