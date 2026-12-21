import os


os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "hide"
import pygame


def main():
    try:
        pygame.mixer.init()
    except pygame.error as e:
        print("initialization error failed!", e)
        return

    folder = "song.mp3"

    if not os.path.isdir(folder):
        print(f"Folder '{folder}' not found")
        return

    mp3_files = [file for file in os.listdir(folder) if file.endswith(".mp3")]

    if not mp3_files:
        print("No mp3 files found")
        return
    
    print("*******MP3 PLAYER*******")
    print("My song list:")
    for index, song in enumerate(mp3_files, start=1):
        print(f"{index}. {song}")

        choice_input = input("enter the song # to play (or 'Q' to quit): ")
        if choice_input.lower() == 'q':
            print("bye enjoy!")
            break                       #break instead of return always remember gng


        if not choice_input.isdigit():
            print("Please enter a valid nummber")
            continue
if __name__ == "__main__":
    main()  