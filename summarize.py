from google.oauth2 import service_account
from googleapiclient.discovery import build
from dotenv import load_dotenv
import os
import requests
from datetime import datetime
from openai import OpenAI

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

print(text)

# # text contains most recent meeting notes now ----------------------------------------------------------------
# # AI summarizer: Hugging face model


today = datetime.now().strftime("%m/%d/%Y")

client = OpenAI(
    base_url="https://router.huggingface.co/v1",
    api_key=os.environ["HF_TOKEN"],
)

content = f"""Here are the meeting notes from {today}: {text}

These notes contain both "Before-Meeting Update" and "Post-Meeting Update" sections. Generate a comprehensive meeting summary with the following structure:

**FORMAT:**

{today} Meeting Summary

**What We Worked On:**
[2-3 sentences describing the team's focus and accomplishments during the meeting. Be specific about what was discussed, decided, or built. Use "we".]

**Individual Updates:**

[For each person mentioned, provide:]
**[Name]:**
- Before meeting: [What they completed since last meeting]
- During meeting: [What they worked on in today's meeting]
- Next steps: [What they'll work on until next meeting]

**GUIDELINES:**
- Extract pre-meeting info from "Before-Meeting Update" section
- Extract post-meeting info from "Post-Meeting Update" section
- Be specific with technical details (e.g., "finished API optimization" not just "worked on code")
- Keep each person's update to 2-3 concise bullet points
- Use natural, conversational language
- If someone isn't mentioned in pre or post sections, only include the sections where they appear

**EXAMPLE:**

{today} Meeting Summary

**What We Worked On:**
We read and analyzed the Social RAG paper, comparing PaperPing's approach to our Community RAG platform. The team also made progress on UI updates, bot logic implementation, and dataset annotations with feedback revisions.

**Individual Updates:**

**Mira:**
- Before meeting: Reduced API calls to Club Table to only call once until new writes occur, converted one page to new UI
- During meeting: Updated another UI page (club lead pages and Access Requests remaining)
- Next steps: Complete full UI conversion

**Arya:**
- Before meeting: Analyzed handle_typing_event and handle_message_event functions, structured event types with type/data fields, added "REMINDER" action
- During meeting: Fixed errors in event handling functions, created basic version of all three functions
- Next steps: Complete function implementation, add Event details and database message handling, test logic, read Social RAG paper

**Kimaya:**
- Before meeting: Finished assigned rows in chat logs, assigned user query types and noted failures
- During meeting: Read Social RAG paper, took notes on PaperPing vs ComRAG differences and research contributions
- Next steps: Finish reading remaining paper sections and take additional notes over the weekend

Keep the summary informative but scannable - detailed enough to be meaningful, concise enough to read quickly.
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

# #DEBUGGING: print(completion.choices[0].message.content)
# #add summary to a file for debugging purposes
with open("summary.txt", "w") as f:
    f.write(completion.choices[0].message.content)


#---------------------------------------------------------
# now send this to discord 
webhook_url = os.environ["WEBHOOK_URL"]

# Send as file attachment
with open("summary.txt", "rb") as f:
    files = {"file": ("meeting_summary.txt", f)}
    today = datetime.now().strftime("%m/%d/%Y")
    data = {"content": f"Meeting Summary for {today}"}
    response = requests.post(webhook_url, files=files, data=data)
    print(f"Message sent: {response.status_code}")
