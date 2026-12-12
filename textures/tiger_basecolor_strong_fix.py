import numpy as np
from PIL import Image
import sys

# Load original texture
img = Image.open(r"C:/Users/tamil/Downloads/vandalur tiger redemption/textures/tiger_3d_model_basecolor.png")
pixels = np.array(img, dtype=np.float32) / 255.0
h, w, c = pixels.shape

print(f"Loaded image: {w}x{h}")

# Define grey detection - more strict to identify only problematic gaps
r, g, b, a = pixels[:,:,0], pixels[:,:,1], pixels[:,:,2], pixels[:,:,3] if c == 4 else np.ones_like(r)
max_rgb = np.maximum(np.maximum(r, g), b)
min_rgb = np.minimum(np.minimum(r, g), b)
saturation = max_rgb - min_rgb

# Grey pixels: very low saturation (indicating grey gaps between UV islands)
# These are the problematic grey patches
is_grey_gap = (saturation < 0.05) & (max_rgb > 0.2) & (max_rgb < 0.8)

print(f"Grey gap pixels: {np.sum(is_grey_gap)}")

# Create inpainted version
result = pixels.copy()

# Stronger diffusion-based inpaint
# Use multiple iterations with increasing influence
for iteration in range(200):
    new_result = result.copy()

    # For each grey pixel, compute weighted average of 8-connected neighbors
    for dy in [-1, 0, 1]:
        for dx in [-1, 0, 1]:
            if dx == 0 and dy == 0:
                continue

            # Neighborhood indices with boundary handling
            ny = np.clip(np.arange(h) + dy, 0, h-1)
            nx = np.clip(np.arange(w) + dx, 0, w-1)

            # Shift the is_grey_gap mask
            shifted = np.zeros_like(is_grey_gap)
            shifted[ny, nx] = is_grey_gap[np.arange(h)[:, None], np.arange(w)]

            # Blend non-grey neighbors into grey pixels
            mask = shifted & is_grey_gap
            if np.any(mask):
                blend_factor = min(0.5, iteration * 0.002)
                new_result[mask] = result[mask] * (1 - blend_factor) + result[ny[mask], nx[mask]] * blend_factor

    result = new_result
    if iteration % 50 == 0:
        print(f"Iteration {iteration}: grey pixels remaining = {np.sum(is_grey_gap & (saturation < 0.02))}")

# Ensure alpha is 1
if c == 4:
    result[:,:,3] = 1.0

# Convert back to uint8
result_uint8 = (result * 255).astype(np.uint8)
img_out = Image.fromarray(result_uint8, 'RGBA' if c == 4 else 'RGB')
img_out.save(r"C:/Users/tamil/Downloads/vandalur tiger redemption/textures/tiger_3d_model_basecolor_strong.png")
print("Saved strong fix to: tiger_3d_model_basecolor_strong.png")

# Count remaining grey pixels
r2, g2, b2 = result[:,:,0]/255, result[:,:,1]/255, result[:,:,2]/255
max2 = np.maximum(np.maximum(r2, g2), b2)
min2 = np.minimum(np.minimum(r2, g2), b2)
sat2 = max2 - min2
remaining_grey = np.sum((sat2 < 0.05) & (max2 > 0.2) & (max2 < 0.8))
print(f"Final grey gap pixels: {remaining_grey}")