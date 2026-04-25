import pygame
import os

pygame.init()
pygame.mixer.init()

WIDTH, HEIGHT = 600, 300
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Music Player")

font = pygame.font.SysFont("Arial", 28)

playlist = [
    "music_player/music/track1.mp3",
    "music_player/music/track2.mp3",
    "music_player/music/track3.mp3"
]

current_track = 0
is_playing = False

def play_music():
    global is_playing
    pygame.mixer.music.load(playlist[current_track])
    pygame.mixer.music.play()
    is_playing = True

def stop_music():
    global is_playing
    pygame.mixer.music.stop()
    is_playing = False

def next_track():
    global current_track
    current_track = (current_track + 1) % len(playlist)
    play_music()

def previous_track():
    global current_track
    current_track = (current_track - 1) % len(playlist)
    play_music()

done = False
clock = pygame.time.Clock()

while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_p:
                play_music()

            elif event.key == pygame.K_s:
                stop_music()

            elif event.key == pygame.K_n:
                next_track()

            elif event.key == pygame.K_b:
                previous_track()

            elif event.key == pygame.K_q:
                done = True

    screen.fill((240, 240, 240))

    title = font.render("Music Player", True, (0, 0, 0))
    screen.blit(title, (200, 30))

    track_name = os.path.basename(playlist[current_track])
    track_text = font.render(f"Current track: {track_name}", True, (0, 0, 0))
    screen.blit(track_text, (130, 100))

    controls = font.render("P=Play  S=Stop  N=Next  B=Back  Q=Quit", True, (0, 0, 0))
    screen.blit(controls, (50, 180))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()