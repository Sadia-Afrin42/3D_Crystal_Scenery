from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *
import math

eyeX, eyeY, eyeZ = 15, 10, 30
lookX, lookY, lookZ = 0, 0, 0
upX, upY, upZ = 0, 1, 0

lastX, lastY = 0, 0
isDragging = False

def init():
    glClearColor(0.02, 0.02, 0.05, 1.0) 
    glEnable(GL_DEPTH_TEST) 
    
    glEnable(GL_LIGHTING)
    glEnable(GL_LIGHT0)
    glEnable(GL_COLOR_MATERIAL)
    glLightfv(GL_LIGHT0, GL_POSITION, [0, 20, 10, 1])

    glEnable(GL_FOG)
    glFogfv(GL_FOG_COLOR, [0.02, 0.02, 0.05, 1.0])
    glFogi(GL_FOG_MODE, GL_EXP2)
    glFogf(GL_FOG_DENSITY, 0.03)
    glEnable(GL_BLEND) 
    glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)

def drawCrystal(h, color):
    glColor4f(color[0], color[1], color[2], 1.0) 
    glPushMatrix()
    glScalef(1, h, 1)
    glutSolidCube(2)
    glPopMatrix()
    
    glPushMatrix()
    glTranslatef(0, h, 0)
    glRotatef(-90, 1, 0, 0)
    glutSolidCone(1.4, 2, 10, 10)
    glPopMatrix()

def showScreen():
    global eyeX, eyeY, eyeZ
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluPerspective(60, 1.33, 1.0, 100.0)

    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()
    gluLookAt(eyeX, eyeY, eyeZ, lookX, lookY, lookZ, upX, upY, upZ)
    
    for x in range(-15, 16, 6):
        for z in range(-15, 16, 6):
            glPushMatrix()
            glTranslatef(x, 0, z)
            h = 3 + (abs(x+z) % 4)
            if (x+z) % 2 == 0:
                drawCrystal(h, [0.0, 0.8, 1.0]) 
            else:
                drawCrystal(h, [0.8, 0.2, 1.0]) 
            glPopMatrix()

    glutSwapBuffers()


def mouseFunc(button, state, x, y):
    global isDragging, lastX, lastY
    if button == GLUT_LEFT_BUTTON:
        if state == GLUT_DOWN:
            isDragging = True
            lastX, lastY = x, y
        else:
            isDragging = False

def motionFunc(x, y):
    global eyeX, eyeZ, lastX, lastY, isDragging
    if isDragging:
        dx = x - lastX
        eyeX += dx * 0.1
        lastX, lastY = x, y
        glutPostRedisplay()

def specialKeys(key, x, y):
    global eyeZ, eyeX
    if key == GLUT_KEY_UP: eyeZ -= 1.0
    elif key == GLUT_KEY_DOWN: eyeZ += 1.0
    elif key == GLUT_KEY_LEFT: eyeX -= 1.0
    elif key == GLUT_KEY_RIGHT: eyeX += 1.0
    glutPostRedisplay()

def normalKeys(key, x, y):
    global eyeY
    if key == b'a' or key == b'A': eyeY += 1.0
    elif key == b'b' or key == b'B': eyeY -= 1.0
    glutPostRedisplay()


glutInit()
glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB | GLUT_DEPTH)
glutInitWindowSize(800, 600)
glutCreateWindow(b"3D Crystal Scenery - Blending/Shading/Fog")
init()

glutDisplayFunc(showScreen)
glutSpecialFunc(specialKeys)
glutKeyboardFunc(normalKeys)
glutMouseFunc(mouseFunc)
glutMotionFunc(motionFunc)

glutMainLoop()