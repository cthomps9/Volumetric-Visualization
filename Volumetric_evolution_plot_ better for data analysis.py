"""
Created in 10/15/2024

This script is a high-performance 4D visualization tool designed to render time-lapse volumetric data (like a 3D microscopy stack) and 
allow interactive navigation through time. It leverages Mayavi for 3D rendering and TraitsUI for the graphical user interface.
Significantly better for data analysis. 

@author: thompson.3962

"""
import numpy as np
import tifffile
from mayavi import mlab
from traits.api import HasTraits, Range
from traitsui.api import View, Item

# Load the TIFF stack once and store it in memory
tif_stack_path = r"H:\\hyperstack.tif"
tif_stack = tifffile.imread(tif_stack_path)  
time_points, num_slices, height, width = tif_stack.shape

# Mayavi figure setup
mlab.figure(size=(1000, 1000), bgcolor=(0, 0, 0))

# Initialize the scalar field with the first time point
data = tif_stack[0]
src = mlab.pipeline.scalar_field(data)
volume = mlab.pipeline.volume(src)
volume.module_manager.scalar_lut_manager.lut_mode = 'hot'

# Create a class to manage the time slider
class TimeSlider(HasTraits):
    time_point = Range(0, time_points - 1, 0)  # Time point slider

    # Function to update the volume with the new time point
    def _time_point_changed(self):
        # Get the current view (azimuth, elevation, distance, focalpoint)
        current_view = mlab.view()

        # Update only the scalar data in the existing plot, no need to clear or reset
        src.mlab_source.scalars = tif_stack[self.time_point]

        # Restore the current view (azimuth, elevation, distance, and focal point)
        mlab.view(*current_view)  

        # Ensure that UI events are processed correctly
        mlab.process_ui_events()

# Create the slider object
slider = TimeSlider()

# Create the Traits UI view for the slider, increasing its size and behavior
view = View(
    Item('time_point', label='Time Point', width=800),  # Increase the width of the slider
    resizable=True,  # Make the window resizable
    title='Time Slider',
)

slider.configure_traits(view=view)

mlab.show(stop=True)  

mlab.close(all=True)
