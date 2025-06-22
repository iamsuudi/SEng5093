import os
# Force PyOpenGL to use the GLX backend for Xwayland compatibility
os.environ['PYOPENGL_PLATFORM'] = 'glx'

from OpenGL.GL import *
from OpenGL.GLUT import *

def display():
    glClear(GL_COLOR_BUFFER_BIT)
    # Draw the "Classic" GLUT Teapot
    glColor3f(0.0, 1.0, 1.0) # Cyan
    glutWireTeapot(0.5) 
    glFlush()

# Initialize GLUT
glutInit()
glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)
glutInitWindowSize(500, 500)
glutCreateWindow("Arch Linux GLUT Test")

# Register the "display" function as a callback
glutDisplayFunc(display)

# Start the automated loop
glutMainLoop()
