import os
# Essential for Arch Linux/Wayland compatibility
os.environ['PYOPENGL_PLATFORM'] = 'glx'

from OpenGL.GL import *
from OpenGL.GLUT import *

def display():
    # Clear the screen to black
    glClear(GL_COLOR_BUFFER_BIT)
    
    # Start drawing a Triangle
    glBegin(GL_TRIANGLES)
    
    # Vertex 1: Bottom Left (Red)
    glColor3f(1.0, 0.0, 0.0)
    glVertex2f(-0.6, -0.6)
    
    # Vertex 2: Bottom Right (Green)
    glColor3f(0.0, 1.0, 0.0)
    glVertex2f(0.6, -0.6)
    
    # Vertex 3: Top Middle (Blue)
    glColor3f(0.0, 0.0, 1.0)
    glVertex2f(0.0, 0.6)
    
    glEnd()

    glFlush()

# Standard GLUT Initialization
glutInit()
glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)
glutInitWindowSize(500, 500)
glutCreateWindow(b"2D Triangle - Arch Linux")

glutDisplayFunc(display)
glutMainLoop()
