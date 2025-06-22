import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import * # Helper library for 3D perspective

def main():
    pygame.init()
    display = (800, 600)
    pygame.display.set_mode(display, DOUBLEBUF | OPENGL)
    
    # Set up 3D Perspective
    # Field of view (45 deg), Aspect Ratio, Near clipping, Far clipping
    gluPerspective(45, (display[0]/display[1]), 0.1, 50.0)
    
    # Move the "camera" back 5 units so we can see the center (0,0,0)
    glTranslatef(0.0, 0.0, -5)

    rot_x, rot_y = 0, 0

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return

        # INTERACTION: Check for arrow keys to update rotation values
        keys = pygame.key.get_pressed()
        if keys[K_LEFT]:  rot_y -= 2
        if keys[K_RIGHT]: rot_y += 2
        if keys[K_UP]:    rot_x -= 2
        if keys[K_DOWN]:  rot_x += 2

        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
        
        # Save the current "view", apply rotations, then draw
        glPushMatrix()
        glRotatef(rot_x, 1, 0, 0)
        glRotatef(rot_y, 0, 1, 0)

        glBegin(GL_TRIANGLES)
        glColor3f(1, 0, 0); glVertex3f(-1, -1, 0)
        glColor3f(0, 1, 0); glVertex3f(1, -1, 0)
        glColor3f(0, 0, 1); glVertex3f(0, 1, 0)
        glEnd()
        
        glPopMatrix() # Restore view for the next frame
        pygame.display.flip()
        pygame.time.wait(10)

if __name__ == "__main__":
    main()
