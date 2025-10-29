# ================================
# | Python Pac-man
# | by: slyprid
# ================================
import sys
import pygame
from pygame.locals import *

# ================================
# Static / Constants Variables
# ================================

# ================================
# Structs / Classes
# ================================

# ================================
# Variables
# ================================
isRunning = True

# ================================
# Methods / Functions
# ================================
def init():
    pygame.init()
    screen = pygame.display.set_mode((224, 288))

def check_input():
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()
    pass

def update():
    pass

def draw():
    pygame.display.update()
    pass

# ================================
# Main
# ================================
def main():
    init()

    while isRunning:
        check_input()
        update()
        draw()
