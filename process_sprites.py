import os
from PIL import Image

def split_spritesheet(image_path, output_dir, rows, cols, prefix):
    if not os.path.exists(image_path):
        print(f"File not found: {image_path}")
        return
    
    img = Image.open(image_path)
    width, height = img.size
    frame_width = width // cols
    frame_height = height // rows
    
    os.makedirs(output_dir, exist_ok=True)
    
    count = 1
    for r in range(rows):
        for c in range(cols):
            left = c * frame_width
            top = r * frame_height
            right = left + frame_width
            bottom = top + frame_height
            
            # Crop the frame
            frame = img.crop((left, top, right, bottom))
            
            # Remove white background and make it transparent
            frame = frame.convert("RGBA")
            datas = frame.getdata()
            
            newData = []
            for item in datas:
                # If pixel is white (or very close to white), make it transparent
                if item[0] > 240 and item[1] > 240 and item[2] > 240:
                    newData.append((255, 255, 255, 0))
                else:
                    newData.append(item)
            
            frame.putdata(newData)
            
            # Save frame
            frame.save(os.path.join(output_dir, f"{prefix}_{count}.png"))
            count += 1

# Process all generated spritesheets
base_path = "/home/ubuntu/runcat_365/animations"

# Kong: 3 rows, 4 cols (12 frames)
split_spritesheet(f"{base_path}/kong/kong_spritesheet.png", f"{base_path}/kong", 3, 4, "kong")

# T-Rex: 3 rows, 4 cols (12 frames)
split_spritesheet(f"{base_path}/trex/trex_spritesheet.png", f"{base_path}/trex", 3, 4, "trex")

# Horse: 2 rows, 3 cols (6 frames)
split_spritesheet(f"{base_path}/horse/horse_spritesheet.png", f"{base_path}/horse", 2, 3, "horse")

# Cat: 2 rows, 3 cols (6 frames)
split_spritesheet(f"{base_path}/cat/cat_spritesheet.png", f"{base_path}/cat", 2, 3, "cat")

# Dino: 3 rows, 4 cols (12 frames total, some might be empty but that's okay)
split_spritesheet(f"{base_path}/dinosaur/dino_spritesheet.png", f"{base_path}/dinosaur", 3, 4, "dino")

# Dragon: 2 rows, 4 cols (8 frames)
split_spritesheet(f"{base_path}/dragon/dragon_spritesheet.png", f"{base_path}/dragon", 2, 4, "dragon")

# Burger: 1 row, 4 cols (4 frames)
split_spritesheet(f"{base_path}/burger/burger_spritesheet.png", f"{base_path}/burger", 1, 4, "burger")

# Traffic Light: 1 row, 3 cols (3 frames)
split_spritesheet(f"{base_path}/traffic_light/traffic_light_spritesheet.png", f"{base_path}/traffic_light", 1, 3, "traffic")

# Avatar: 3 rows, 3 cols (9 frames)
split_spritesheet(f"{base_path}/avatar/avatar_spritesheet.png", f"{base_path}/avatar", 3, 3, "avatar")

# Fight: 3 rows, 4 cols (12 frames)
split_spritesheet(f"{base_path}/fight/fight_spritesheet.png", f"{base_path}/fight", 3, 4, "fight")

print("Sprites processed successfully.")
