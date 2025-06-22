import os
# Use GLX platform override for Arch Linux Wayland compatibility
os.environ['PYOPENGL_PLATFORM'] = 'glx'

from OpenGL.GL import *
from OpenGL.GLUT import *

def display():
    # Clear the screen to a dark background color
    glClearColor(0.2, 0.2, 0.2, 1.0)
    glClear(GL_COLOR_BUFFER_BIT)
    
    # Set the drawing color to Red
    glColor3f(1.0, 0.0, 0.0)
    
    # Use the 'Fixed Function Pipeline' to draw a Quadrilateral
    glBegin(GL_QUADS)
    
    # Define the 4 vertices of the rectangle
    # The order matters for which way the rectangle 'faces'
    
    # Bottom-left corner (Normalized Device Coordinates)
    glVertex2f(-0.75, -0.5) 
    
    # Bottom-right corner
    glVertex2f( 0.75, -0.5)
    
    # Top-right corner
    glVertex2f( 0.75,  0.5)
    
    # Top-left corner
    glVertex2f(-0.75,  0.5)

    glEnd()

    # Flush the drawing commands to the GPU
    glFlush()

# Initialize GLUT system
glutInit()
# Request single buffered (GLUT_SINGLE) RGB color window
glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)
glutInitWindowSize(600, 400)
glutCreateWindow(b"2D Rectangle on Arch Linux")

# Register the display callback function
glutDisplayFunc(display)

# Enter the GLUT event processing loop
glutMainLoop()
