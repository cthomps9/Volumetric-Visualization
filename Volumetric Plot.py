"""
This code was developed by Hirak Basu and Cristopher Thompson. The purpose of 
this code is to produce volumetric image of the multi angle tirf sim acquired 
images.

Name: Cristopher Thompson
email: thompson.3962@osu.edu 
"""
import numpy as np
import vtk
import tifffile


tif_stack_path = r"D:\Cristopher Thompson Data Collection\Unroofing Treatment\10182024_Unroofing\2nd Attempt\EXP 1\Results\hyperstack.tif"
tif_stack = tifffile.imread(tif_stack_path)
time, num_slices, height, width = tif_stack.shape

# Create a vtkImageData object
image_data = vtk.vtkImageData()
image_data.SetDimensions(width, height, num_slices)

# Set spacing between voxels
spacing = [30.0, 30.0, 50.0]
image_data.SetSpacing(spacing)

# Set the scalar type to unsigned char during allocation
image_data.AllocateScalars(vtk.VTK_UNSIGNED_CHAR, 1)

# Fill vtkImageData with pixel values from the TIFF stack
for i in range(num_slices):
    for y in range(height):
        for x in range(width):
            image_data.SetScalarComponentFromFloat(x, y, i, 0, tif_stack[i, y, x])

# Create a vtkVolumeRayCastMapper
volume_mapper = vtk.vtkSmartVolumeMapper()
volume_mapper.SetInputData(image_data)

# Create a vtkColorTransferFunction
color_transfer_function = vtk.vtkColorTransferFunction()
color_transfer_function.AddRGBPoint(0, 0, 0, 0)   # Black background
color_transfer_function.AddRGBPoint(255, 1, 0, 0)  # White intensities mapped to red

# Create a vtkPiecewiseFunction for scalar opacity
scalar_opacity = vtk.vtkPiecewiseFunction()
scalar_opacity.AddPoint(0, 0.0)   # Scalar value of 0 mapped to opacity 0 (transparent)
scalar_opacity.AddPoint(255, 1.0)  # Scalar value of 255 mapped to opacity 1 (opaque)

# Create a vtkVolumeProperty
volume_property = vtk.vtkVolumeProperty()
volume_property.SetColor(color_transfer_function)
volume_property.SetScalarOpacity(scalar_opacity)  # Set scalar opacity

# Create a vtkVolume
volume = vtk.vtkVolume()
volume.SetMapper(volume_mapper)
volume.SetProperty(volume_property)

# Create a vtkRenderer
renderer = vtk.vtkRenderer()
renderer.AddVolume(volume)
renderer.SetBackground(1, 1, 1)  # Set background color to white

# Create a vtkRenderWindow
render_window = vtk.vtkRenderWindow()
render_window.AddRenderer(renderer)

class CustomInteractorStyle(vtk.vtkInteractorStyleTrackballCamera):
    def __init__(self):
        self.AddObserver("LeftButtonPressEvent", self.LeftButtonPressEvent)
        self.AddObserver("LeftButtonReleaseEvent", self.LeftButtonReleaseEvent)
        self.AddObserver("RightButtonPressEvent", self.RightButtonPressEvent)
        self.AddObserver("RightButtonReleaseEvent", self.RightButtonReleaseEvent)
        self.AddObserver("MouseMoveEvent", self.MouseMoveEvent)
        self.left_button_down = False
        self.right_button_down = False

    def LeftButtonPressEvent(self, obj, event):
        self.left_button_down = True
        self.OnLeftButtonDown()

    def LeftButtonReleaseEvent(self, obj, event):
        self.left_button_down = False
        self.OnLeftButtonUp()

    def RightButtonPressEvent(self, obj, event):
        self.right_button_down = True
        self.OnRightButtonDown()

    def RightButtonReleaseEvent(self, obj, event):
        self.right_button_down = False
        self.OnRightButtonUp()

    def MouseMoveEvent(self, obj, event):
        if self.left_button_down:
            self.OnMouseMove()
            self.OnLeftButtonDown()
        elif self.right_button_down:
            self.OnMouseMove()
            self.Pan()



# Create a vtkRenderWindowInteractor
render_window_interactor = vtk.vtkRenderWindowInteractor()
render_window_interactor.SetRenderWindow(render_window)
render_window_interactor.SetInteractorStyle(CustomInteractorStyle())

# Initialize and start the interactor
render_window.Render()
render_window_interactor.Start()
