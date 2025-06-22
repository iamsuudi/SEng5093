import os
os.environ['PYOPENGL_PLATFORM'] = 'glx'

from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *

# Rotation variables
angle_x, angle_y = 0, 0

def draw_cube():
    """ Defines the 6 faces of a cube using GL_QUADS """
    glBegin(GL_QUADS)
    
    # Top face (Green)
    glColor3f(0.0, 1.0, 0.0)
    glVertex3f( 1.0, 1.0, -1.0); glVertex3f(-1.0, 1.0, -1.0)
    glVertex3f(-1.0, 1.0,  1.0); glVertex3f( 1.0, 1.0,  1.0)
    
    # Bottom face (Orange)
    glColor3f(1.0, 0.5, 0.0)
    glVertex3f( 1.0, -1.0,  1.0); glVertex3f(-1.0, -1.0,  1.0)
    glVertex3f(-1.0, -1.0, -1.0); glVertex3f( 1.0, -1.0, -1.0)
    
    # Front face (Red)
    glColor3f(1.0, 0.0, 0.0)
    glVertex3f( 1.0,  1.0, 1.0); glVertex3f(-1.0,  1.0, 1.0)
    glVertex3f(-1.0, -1.0, 1.0); glVertex3f( 1.0, -1.0, 1.0)
    
    # Back face (Yellow)
    glColor3f(1.0, 1.0, 0.0)
    glVertex3f( 1.0, -1.0, -1.0); glVertex3f(-1.0, -1.0, -1.0)
    glVertex3f(-1.0,  1.0, -1.0); glVertex3f( 1.0,  1.0, -1.0)
    
    # Left face (Blue)
    glColor3f(0.0, 0.0, 1.0)
    glVertex3f(-1.0,  1.0,  1.0); glVertex3f(-1.0,  1.0, -1.0)
    glVertex3f(-1.0, -1.0, -1.0); glVertex3f(-1.0, -1.0,  1.0)
    
    # Right face (Violet)
    glColor3f(1.0, 0.0, 1.0)
    glVertex3f(1.0,  1.0, -1.0); glVertex3f(1.0,  1.0,  1.0)
    glVertex3f(1.0, -1.0,  1.0); glVertex3f(1.0, -1.0, -1.0)
    
    glEnd()

def display():
    global angle_x, angle_y
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()
    
    # Move the cube back and rotate it
    glTranslatef(0.0, 0.0, -6.0)
    glRotatef(angle_x, 1, 0, 0)
    glRotatef(angle_y, 0, 1, 0)
    
    draw_cube()
    glutSwapBuffers()

def special_keys(key, x, y):
    """ Handle Arrow Keys for interaction """
    global angle_x, angle_y
    if key == GLUT_KEY_UP:    angle_x -= 5
    if key == GLUT_KEY_DOWN:  angle_x += 5
    if key == GLUT_KEY_LEFT:  angle_y -= 5
    if key == GLUT_KEY_RIGHT: angle_y += 5
    glutPostRedisplay() # Tell GLUT to redraw the screen

# Setup
glutInit()
glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB | GLUT_DEPTH)
glutInitWindowSize(800, 600)
glutCreateWindow(b"3D Cube - Use Arrow Keys")

# Enable Depth Testing (so faces hide correctly behind each other)
glEnable(GL_DEPTH_TEST)

# Perspective setup
glMatrixMode(GL_PROJECTION)
gluPerspective(45, (800/600), 0.1, 50.0)
glMatrixMode(GL_MODELVIEW)

glutDisplayFunc(display)
glutSpecialFunc(special_keys)
glutMainLoop()
