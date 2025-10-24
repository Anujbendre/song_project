import time
import pygame
pygame.mixer.init()
pygame.mixer.music.load("Aaram Aata Hai Deedar Se Tere Lyrics.mp3")
pygame.mixer.music.play()
lyrics = [
    ("🎶 Aram ata hai 💫", 5),
    ("🌙 Didar se tere 💞", 3),
    ("😊 Mit jate hai 💭", 2),
    ("💔 Sare gum 😌", 2),  
    ("🙏 Hai ye dua ke 🌷", 1),
    ("💖 Tujhe dekhte 😍", 3),
    ("👀 Dekhte hi nikl 💨", 2),
    ("💫 Jaye dum ❤️", 3),
    ("🤲 Sukrana chahe 💐", 2),
    ("🌈 Main jitna bhi krlu 🌟", 2),
    ("✨ Fir bhi rahega 💕", 2),
    ("🌹 Vo km 💖", 2)
]
for line, delay in lyrics:
    print(line)
    time.sleep(delay)
while pygame.mixer.music.get_busy():
    time.sleep(1)
print("\n🎧 Hope you liked it! 💫🎶")