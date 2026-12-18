import os
os.envrion[PYGAME_HIDE_SUPPORT_PROMPT] = "hide"
import pygame

def main():

    try:
        pygame.mixer.init()
    except pygame.error as e:
        print("initialization error failed! ", e)
        return 
    



if __name__ == "__main__":
    main()