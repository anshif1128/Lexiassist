# LexiAssist

LexiAssist is a responsive Flask + Bootstrap prototype for first-step legal guidance. It uses a predefined dataset and keyword matching for hackathon demonstrations, not model training.

## Features

- Chat-style legal assistant for English and Tamil.
- Domain detection for women-related issues, consumer complaints, and property disputes.
- Simple-language law explanation, steps, helplines, support links, and complaint CTA.
- Browser voice input and speech output through Web Speech APIs.
- Twilio-compatible phone-call prototype using speech gather and voice TwiML.

## Run Locally

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

Open `http://127.0.0.1:5000`.

## Twilio Voice Demo

Expose the local server with a public HTTPS tunnel, then set your Twilio phone number voice webhook to:

```text
https://YOUR_PUBLIC_URL/voice/answer
```

For Tamil voice prompt:

```text
https://YOUR_PUBLIC_URL/voice/answer?lang=ta
```

The voice flow is:

1. User calls the Twilio number.
2. LexiAssist answers and asks for the legal issue.
3. Twilio speech recognition sends the transcript to `/voice/process`.
4. LexiAssist matches the dataset domain and speaks first-step guidance.
5. The call ends politely.

## Safety Note

This project is only a first-step guidance system. It does not replace lawyers, police stations, courts, or emergency services.
