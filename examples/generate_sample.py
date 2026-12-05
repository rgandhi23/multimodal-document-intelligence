"""Create a synthetic invoice image for a safe demo."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

image = Image.new("RGB", (1100, 1400), "white")
draw = ImageDraw.Draw(image)
font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 38) if Path("/System/Library/Fonts/Supplemental/Arial.ttf").exists() else ImageFont.load_default()
lines = ["SAMPLE INVOICE - SYNTHETIC DATA", "Vendor: North Harbor Supplies", "Invoice Number: INV-1042",
         "Invoice Date: 2026-12-05", "Item: Office supplies", "Subtotal: 100.00", "Tax: 8.25",
         "Total: 108.25", "Currency: USD"]
for i, line in enumerate(lines):
    draw.text((70, 90 + i * 105), line, fill="#172b4d", font=font)
image.save("sample-invoice.png")
print("Created sample-invoice.png")
