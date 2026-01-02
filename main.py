from PIL import Image
import pytesseract

# Tell Python where Tesseract is installed
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# Open the image
img = Image.open("images/sample.png")

# Extract text
text = pytesseract.image_to_string(img)

# Print result
print("Extracted Text:")
print(text)

# Save text to file
with open("output/result.txt", "w", encoding="utf-8") as file:
    file.write(text)

print("Text saved to output/result.txt")

