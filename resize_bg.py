from PIL import Image

img = Image.open("white-dots-on-a-black-background-bokeh.gif")
img = img.resize((900,625))
img.save("bg_resized.gif")

print("Image resized!")