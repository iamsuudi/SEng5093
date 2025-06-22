import OpenGL.GL as gl
from OpenGL.GLU import *
from OpenGL.GLUT import *

def check_version():
    # This requires an active context, but we can check imports first
    print("PyOpenGL imported successfully!")
    try:
        # Check if we can find the GL library
        print(f"GL Provider: {gl.__name__}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    check_version()
