from PIL import Image

try:
    image = Image.open('lib_basics/images.jpeg')
    image.save('output_image.png')
    print("Image successfully converted to output_image.png")
except FileNotFoundError:
    print("Error: The file 'input_image.jpg' was not found.")
except Exception as e:
    print(f"An error occurred: {e}")

