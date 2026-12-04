from tkinter import Image

import requests
import streamlit as st

API_KEY = "kGGbRdqMnNWWgWf8Hq8M6cfgWtMQdJGgfdbQMkLN"
url = "https://api.nasa.gov/planetary/apod/?api_key=kGGbRdqMnNWWgWf8Hq8M6cfgWtMQdJGgfdbQMkLN"

request = requests.get(url)
data = request.json()


title = data["title"]
image_url = data["url"]
explanation = data["explanation"]

image_path = "img.png"
img_request = requests.get(image_url)


with open("image_path", "wb") as f:
    f.write(img_request.content)

st.title("title")
st.image("image.jpg" , use_column_width=True)
st.write(explanation)







