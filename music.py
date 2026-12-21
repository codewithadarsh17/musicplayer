from ast import While
import os


os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "hide"
import pygame

def play_music(folder, song_name):

    file_path = os.path.join(folder, song_name)

    if not os.path.exists(file_path):
        print("file not found")
        return

    pygame.mixer.music.load(file_path)
    pygame.mixer.music.play()


    print(f"Now playing: {song_name}")
    print("Commands: [P]ause, [R]esume, [S]top")

    while True:
        command = input("> ").upper()

        if command == "P":
            pygame.mixer.music.pause()
            print("Music is paused")

        elif command == "R":
            pygame.mixer.music.unpause()
            print("Music is resumed")
        elif command == "S":

            pygame.mixer.music.stop()
            return
        else:
            print("command is invalid")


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
    
    while True:
        print("*******MP3 PLAYER*******")
        print("My song list:")
        for index, song in enumerate(mp3_files, start=1):
            print(f"{index}. {song}")

        choice_input = input("\nenter the song # to play (or 'Q' to quit): ")
        if choice_input.lower() == 'q':
            print("bye enjoy!")
            break   #using break to exit gng 

        if not choice_input.isdigit():
            print("Please enter a valid number")
            continue #continue to continue ;p

        choice = int(choice_input) - 1
        if 0 <= choice < len(mp3_files):
            play_music(folder, mp3_files[choice])
        else:
            print("invalid choice, you gotta try again")


if __name__ == "__main__":
    main()