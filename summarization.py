# User can paste any text data - summarize the text data
# Input - user text content
# Output - summarized text data
# approach: user text content -> pasted in Streamlit UI -> LLM -> summarized text data -> UI
# !pip install streamlit
# https://docs.streamlit.io/

# Create an ec2 instance - server
# Push the code to the instance
# install and run the code
# localhost runs - testing
# website, you can also test
#

import streamlit as st 
import base64
import os
from google import genai
from google.genai import types
# A library which helps in building User interface [UI] in faster turnaround time
# im working on a project right now where customers give us free text feedback, 
# and we need to categorise it, how would you solve it Sir

# Input: Text Feedback
# Output: Categories ["sales", "customer service", "Operations"]
# is this  project is a restapi
st.title("Summarization Application")
st.subheader("User can paste any text data that needs to be summarized")


txt = st.text_area(
    "Text to Summarize",)
print(txt)

# To run this code you need to install the following dependencies:
# pip install google-genai
# initializing the client
client = genai.Client(
    api_key="api_key",
)
# Prompt development
system_message = '''Your an Analyst who is good at summarizing and classifying the text.
Step 1: Summarize the below content in a sentence.
Step 2: Classify the content in to the following categories. Categories include: "sales", "customer service", "Operations"
Content: '''
output_format = '''{
    "summarized_content": "<Summarized content>",
    "classification": "<classified categories"
}'''
prompt = system_message + txt + output_format

model = "gemini-2.0-flash"
contents = [
    types.Content(
        role="user",
        parts=[
            types.Part.from_text(text=prompt),
        ],
    ),
]
# Get response from LLM - LLM Settings
generate_content_config = types.GenerateContentConfig(
        temperature=0.01, # more determinstic less temperature, high temperature close to 2 is more creative
        response_mime_type="text/plain",
    )
response = client.models.generate_content(model=model,
                               contents=contents,
                               config=generate_content_config)
print(response.text)
import json

json_output = json.loads(str(response.text).replace("```json","").replace("```",""))
st.subheader("Summarized content:")
st.write(json_output['summarized_content'])
st.subheader("Classification:")
st.write(json_output['classification'])
