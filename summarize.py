from google.oauth2 import service_account
from googleapiclient.discovery import build
from dotenv import load_dotenv
import os
import requests
from datetime import datetime

load_dotenv()

SCOPES = ['https://www.googleapis.com/auth/documents.readonly']
CREDIENTIALS = 'credientials.json' 
DOC_ID = os.environ["DOC_ID"]

credentials = service_account.Credentials.from_service_account_file(CREDIENTIALS, scopes=SCOPES)

service = build('docs', 'v1', credentials=credentials)

doc = service.documents().get(documentId=DOC_ID).execute()
content = doc.get('body').get('content')

text = ""
for element in content:
    if 'paragraph' in element:
        for paragraph_element in element['paragraph']['elements']:
            if 'textRun' in paragraph_element:
                text += paragraph_element['textRun']['content']

text = "|".join(text.split('|', 2)[:2])

#DEBUGGING: print(text)

# text contains most recent meeting notes now ----------------------------------------------------------------
# AI summarizer: Hugging face model


today = datetime.now().strftime("%m/%d/%Y")

client = OpenAI(
    base_url="https://router.huggingface.co/v1",
    api_key=os.environ["HF_TOKEN"],
)

content = f"""Here is meeting notes from last meeting: {text}
You are a summarizer assistant that takes the notes and provides a simple 1-2 sentence overview.
Your overview should use the first person (use 'we') to describe completed/in-progress tasks.
Ensure that the overview isn't overly formal/hard to understand. 
After your 1-2 sentence informal overview, please give a simple overview of what each person (indicated with their name) accomplished and will continue working on.
Ensure that this name-specific overview is detailed and specific to that person.
Ensure that your summary is actually shorter than the meeting notes itself.
If no name-specific tasks were mentioned, do not include the name-specific overview, just include the meeting overview.
Here is a good example, with correct formatting:
{today} Meeting overview: We kept working on organizing the dataset into specific categories and also on the club portal.
Mira: Finished the landing page, will continue API optimization
Kyle: Labeled the ground truth columns in the dataset, will begin working on mascot creation
"""


completion = client.chat.completions.create(
    model="zai-org/GLM-5:novita",
    messages=[
        {
            "role": "user",
            "content": content
        }
    ],
)

#DEBUGGING: print(completion.choices[0].message.content)

#---------------------------------------------------------
# now send this to discord 

summary = completion.choices[0].message.content

webhook_url = os.environ["WEBHOOK_URL"]

data = {
    "content": summary
}

response = requests.post(webhook_url, json=data)
print(f"Message sent: {response.status_code}")

