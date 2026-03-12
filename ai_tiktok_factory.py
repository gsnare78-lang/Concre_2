import random
import moviepy.editor as mp
from gtts import gTTS
from PIL import Image, ImageDraw, ImageFont

# STEP 1 — Generate idea
ideas = [
    "3 facts about space",
    "Powerful mindset lesson",
    "Future of artificial intelligence",
    "3 productivity secrets",
    "Motivation for success"
]

topic = random.choice(ideas)

# STEP 2 — Create script
script = f"Did you know? {topic}. Follow for more amazing facts."

# STEP 3 — Create voice
tts = gTTS(script)
tts.save("voice.mp3")

# STEP 4 — Create image
img = Image.new("RGB", (1080, 1920), color=(20, 20, 20))
draw = ImageDraw.Draw(img)

font = ImageFont.load_default()

draw.text((100, 900), topic, font=font, fill=(255, 255, 255))

img.save("image.png")

# STEP 5 — Create video
image_clip = mp.ImageClip("image.png").set_duration(5)
audio_clip = mp.AudioFileClip("voice.mp3")

video = image_clip.set_audio(audio_clip)

video.write_videofile("tiktok_video.mp4", fps=24)

print("Video created successfully.")
