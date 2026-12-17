from PIL import Image, ImageDraw, ImageFont

# Aapki uploaded photo ka exact naam
input_file = "WhatsApp Image 2026-12-17 at 12.32.37.jpeg"
img = Image.open(input_file).convert("RGB")

# Portrait size mein resize
target_w, target_h = 1000, 1400
img = img.resize((target_w, target_h), Image.Resampling.LANCZOS)

# Cream / Polaroid canvas
border = 60
canvas_w = target_w + border * 2
canvas_h = target_h + border * 2 + 160
canvas = Image.new("RGB", (canvas_w, canvas_h), color=(250, 248, 245))
draw = ImageDraw.Draw(canvas)

# Photo paste karein
canvas.paste(img, (border, border))

# Thin golden border
draw.rectangle([20, 20, canvas_w - 20, canvas_h - 20], outline=(212, 175, 55), width=3)

# Text
font_path = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
try:
    font_title = ImageFont.truetype(font_path, 48)
    font_sub = ImageFont.truetype(font_path, 28)
except Exception:
    font_title = ImageFont.load_default()
    font_sub = ImageFont.load_default()

draw.text((canvas_w // 2, canvas_h - 115), "Our Winter Memories", fill=(35, 35, 35), anchor="mm", font=font_title)
draw.text((canvas_w // 2, canvas_h - 60), "Created with Code & Love", fill=(120, 110, 95), anchor="mm", font=font_sub)

canvas.save("output.png")
print("Done! Saved as output.png")
