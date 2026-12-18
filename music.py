import os
os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "hide"
import pygame

def main():

    try:
        pygame.mixer.init()
    except pygame.error as e:
        print("initialization error failed! ", e)
        return 

    mp3_files = [file for file in os.listdir(folder) if file.endswith(".mp3")]
    print(mp3_files)

    folder = "."

    if not os.path.isdir(folder):
        print(f"Folder '{folder}' not found")
        return 


if __name__ == "__main__":
    main() 