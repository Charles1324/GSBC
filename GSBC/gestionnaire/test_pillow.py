from PIL import Image

im = Image.open("../test_pillow (2).jpg")

# new_width = int(im.width / 5)
# new_height = int(im.height / 5)
# im_resized = im.resize((new_width, new_height))

# im_resized.save("../test_pillow_resized.jpg", quality=72)

print(im.format, im.size, im.mode)