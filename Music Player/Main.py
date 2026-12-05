# Official
import os
import time
import pathlib
import random
import winsound
import sys

# Mine
sys.dont_write_bytecode = True
from MyModules import BatConsole

#======================================================================================================================================================#
version = "2.2.0"

BatConsole.init("Music Player", delay=1)
BatConsole.print_info(BatConsole.project_name_global, info=version)
time.sleep(2)

#======================================================================================================================================================#
# Third
os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "1"
BatConsole.try_import("pygame", name="pygame-ce")
import pygame

BatConsole.try_import("keyboard")
import keyboard

#======================================================================================================================================================#
# Configs
debugging = False

loop_times = 1

folder_name = "MUSIC"

key_end = "F9"
key_pause = "F7"
key_skip = "F8"

#======================================================================================================================================================#
folder_music = pathlib.Path(__file__).resolve().parent / folder_name

audio_extensions = (".mp3", ".wav", ".ogg")
audio_files = []
audio_paused = False
audio_end = False
audio_skipped = False

loop_times_specified = loop_times - 1

#======================================================================================================================================================#
def player_scan():
    global audio_files
    audio_files = []

    # If the folder doesn't exist
    if not folder_music.exists():
        folder_music.mkdir()
        BatConsole.print_warning("Was unable to find the folder, making new one!")

    # Scan for all the files
    for audio_current in os.listdir(folder_music):
        if audio_current.lower().endswith(audio_extensions):
            audio_files.append(audio_current)

def player_main():
    global loop_times
    global loop_times_specified
    global audio_paused
    global audio_end
    global audio_skipped

    player_listener()

    # Main function loader on quit patch, (Evil lambda)
    if audio_end:
        BatConsole.end("End key was pressed", extra=f"{key_end}", delay=random.randint(6,10))
        return

    # Return if already playing
    if audio_paused and not audio_skipped:
        BatConsole.console_title_info("Paused")
        return

    if pygame.mixer_music.get_busy():    
        BatConsole.console_title_info("Running")
        return

    # Loader
    if audio_files:
        time.sleep(3)

        audio_next = random.choice(audio_files)
        audio_display = pathlib.Path(audio_next).stem
        audio_files.remove(audio_next)

        # For if the selected audio file suddenly becomes invalid
        try:
            pygame.mixer.music.load(os.path.join(folder_music, audio_next))
            pygame.mixer_music.play()

            BatConsole.print_info('Remaining', info=f'{len(audio_files)}')
            BatConsole.print_info("Name", info=audio_display)
            print()

        except:
            BatConsole.print_error("Failed to load, skipping!", info=audio_next)
            time.sleep(4)

    # Repeats
    else:
        player_scan()
        loop_times -= 1

        BatConsole.print_debug("End audio value", info=str(audio_end), bool=debugging)

        if loop_times < 0 and not audio_skipped:
            BatConsole.end("Playlist finished", delay=random.randint(5,20))

        elif loop_times_specified == loop_times and not audio_files:
            BatConsole.end("No files found", delay=random.randint(4,12))

        elif audio_skipped and loop_times < 0:
            BatConsole.end("Last song was skipped", delay=random.randint(6,18))

        else:
            extra_loops()

    audio_skipped = False

#======================================================================================================================================================#
# Keybinds
def player_listener():

    if keyboard.is_pressed(key_pause):
        player_listener_pause()

    if keyboard.is_pressed(key_end):
        player_listener_end()

    if keyboard.is_pressed(key_skip):
        player_listener_skip()

# Pause
def player_listener_pause():
    global audio_paused
    audio_paused = not audio_paused

    if audio_paused:
        pygame.mixer_music.pause()
    else:
        pygame.mixer_music.unpause()

    time.sleep(.3)

    BatConsole.print_debug("Paused audio values", info=f"Paused {str(audio_paused)} Skipped {str(audio_skipped)}", bool=debugging)

# End
def player_listener_end():
    global audio_end
    audio_end = True

    BatConsole.print_debug("End key detected", info=str(audio_end), bool=debugging)

    pygame.mixer_music.stop()

# Skip
def player_listener_skip():
    global audio_skipped
    global audio_paused

    audio_skipped = True

    winsound.MessageBeep(winsound.MB_OK)
    pygame.mixer_music.stop()
    BatConsole.console_title_info("Skipped")

    if audio_paused:
        player_listener_pause()

    BatConsole.print_debug("Skipped audio values", info=f"Paused {str(audio_paused)} Skipped {str(audio_skipped)}", bool=debugging)

#======================================================================================================================================================#
def extra_loops():
    global audio_skipped
    global loop_times

    BatConsole.print_spacing(new_line=False)
    BatConsole.print_info("Repeats", info=f'{loop_times}')
    print()

    BatConsole.print_debug("Extra loops called", bool=debugging)

#======================================================================================================================================================#
pygame.mixer.init()
player_scan()

print()
BatConsole.print_info("End", info=key_end)
BatConsole.print_info("Pause", info=key_pause)
BatConsole.print_info("Skip", info=key_skip)
print()

extra_loops()

#======================================================================================================================================================#
while True:
    player_main()

#======================================================================================================================================================#
    time.sleep(.06)

#======================================================================================================================================================#

# Not randomized player
# Remove highlighting the console
# Window size saved
# Easier configs
# Remove needing python
# Add UI somehow