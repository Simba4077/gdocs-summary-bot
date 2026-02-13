# Meeting Notes Summarizer

Reads meeting notes from Google Docs, summarizes them with AI, and posts to Discord.

## What You Need

- Google Cloud credentials (JSON file)
- Hugging Face API token
- Discord webhook URL

## Setup

### Google Cloud Credentials

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project
3. Enable these APIs:
   - Google Docs API
   - Google Sheets API
   - Google Drive API
4. Set up OAuth consent screen:
   - Choose "External"
   - Add required info (app name, email)
   - Add scopes: documents, spreadsheets, drive
   - Add yourself as a test user
5. Create credentials:
   - Go to Credentials → Create Credentials → OAuth client ID
   - Choose "Desktop app"
   - Download the JSON file and save as `credentials.json`

### Environment Variables

Create a `.env` file:
```
HF_TOKEN = your_hugging_face_token
WEBHOOK_URL = your_webhook_url
DOC_ID = your_doc_id

```

Get your token from [Hugging Face settings](https://huggingface.co/settings/tokens).

### Discord Webhook

1. Go to your Discord channel settings
2. Integrations → Webhooks → Create webhook
3. Copy the webhook URL and add it to your env

### Document ID

Set `DOC_ID` to your Google Doc's ID (found in the URL):
```
https://docs.google.com/document/d/YOUR_DOC_ID_HERE/edit
```

## Installation
```bash
pip install google-auth-oauthlib google-auth-httplib2 google-api-python-client
pip install openai python-dotenv requests
```

## Usage
```bash
python summarize.py
```

The script will read your meeting notes, generate a summary using the `zai-org/GLM-5:novita` model (free tier, <$0.10), and post to Discord with the current date.

## Customization

**Change the parser:** The script uses `|` as a delimiter. Modify this line to match your format:
```python
text = "|".join(text.split('|', 2)[:2])
```

**Change the model:** Replace the Hugging Face API section with any other provider (OpenAI, Anthropic, etc.).

## License

MIT License

Copyright (c) 2026

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.