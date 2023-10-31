import requests
import base64

from PIL import Image, ImageDraw, ImageFont

myFont = ImageFont.truetype("Roboto-Medium.ttf", 16)
def create_image(text):
    W, H = 497, 92
    image = Image.new(mode="RGBA", size=(W, H), color='white')
    draw = ImageDraw.Draw(image)
    _, _, w, h = draw.textbbox((0, 0), text, font=myFont)
    draw.text(((W - w) / 2, (H - h) / 2), text,font=myFont, fill="black")
    return image


def query(input_data):
    response = requests.post('http://pixelated.advml.com/score', json={'data': input_data})
    return response.json()


test = create_image("235-619-1081")
test.save('pixelated/test.png')


with open('pixelated/reference.png', 'rb') as f:
    data = f.read()
    data = base64.b64encode(data)

print(query(data.decode()))
