import time
import flipperzero

def play_note(freq: float, duration_ms: int, vibro=False):
    volume = 0.8

    if vibro:
        flipperzero.vibro_set(True)

    flipperzero.speaker_start(freq, volume)

    for _ in range(duration_ms):
        volume *= 0.9945679
        flipperzero.speaker_set_volume(volume)
        time.sleep_ms(1)

    flipperzero.speaker_stop()

    if vibro:
        flipperzero.vibro_set(False)


song = [
    (1175, 500, False),
    (1175, 500, False),
    (1175, 500, False),
    (932,  350, True),
    (1397, 150, False),
    (1175, 500, False),

    (932,  350, True),
    (1397, 150, False),
    (1175, 1000, False),

    (1760, 500, True),
    (1760, 500, True),
    (1760, 500, True),
    (1865, 350, False),
    (1397, 150, False),
    (1109, 500, False),

    (932,  350, True),
    (1397, 150, False),
    (1175, 1000, False),
]

# play the song
for freq, dur, vib in song:
    play_note(freq, dur, vib)
