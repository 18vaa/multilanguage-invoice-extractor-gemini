from dotenv import load_dotenv
load_dotenv() #init env variables

import streamlit as st
import os
from PIL import Image
import google.generativeai as genai

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

## Function to load Gemini Pro Vision model
model = genai.GenerativeModel("gemini-2.5-pro")
def get_gemini_response(input, image, prompt):
    response = model.generate_content(
        [input, image[0], prompt]
    )
    return response.text

# process the uploaded image and return it in bytes format
def input_image_details(uploaded_file):
    if uploaded_file is not None:
        #read the file into bytes
        bytes_data = uploaded_file.getvalue()

        image_parts = [
            {
                'mime_type': uploaded_file.type, #get mime type of the uploaded file
                'data': bytes_data, #get the bytes data of the uploaded file
            }
        ]
        return image_parts
    else:
        return FileNotFoundError("No file uploaded")


#init our streamlit app
st.set_page_config(page_title="MultiLanguage Invoice Extractor", page_icon=":money_with_wings:")

st.header("MultiLanguage Invoice Extractor")
input = st.text_input("Input prompt: ", key="input")
uploaded_file = st.file_uploader("Upload the invoice image:", type=["jpg", "jpeg", "png"])
image = ""

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Invoice Image", use_container_width=True)

submit = st.button("Tell me about this invoice")

input_prompt = """
You are an expert in understanding invoices. We will upload an image as invoices an you will have to answer any questions based on the uploaded invoice image.
"""

# if submit button is clicked
if submit:
    image_data = input_image_details(uploaded_file)
    response = get_gemini_response(input_prompt, image_data, input)
    st.subheader("The Response is:")
    st.write(response)