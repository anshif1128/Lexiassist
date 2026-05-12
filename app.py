from __future__ import annotations

from html import escape

from flask import Flask, Response, jsonify, render_template, request, url_for

from legal_data import DATA_SOURCES, build_voice_guidance, get_workplace_faq_questions, match_legal_issue


app = Flask(__name__)


def twiml_response(body: str) -> Response:
    return Response(body, mimetype="application/xml")


def say_xml(text: str, language: str = "en-IN") -> str:
    return f'<Say language="{escape(language)}" voice="alice">{escape(text)}</Say>'


@app.get("/")
def index():
    return render_template("index.html", data_sources=DATA_SOURCES, workplace_faqs=get_workplace_faq_questions())


@app.post("/api/legal-assist")
def legal_assist():
    payload = request.get_json(silent=True) or {}
    message = str(payload.get("message", "")).strip()
    language = payload.get("language")

    if not message:
        return jsonify({"error": "Please describe the legal issue first."}), 400

    return jsonify(match_legal_issue(message, language))


@app.route("/voice/answer", methods=["GET", "POST"])
def voice_answer():
    language = request.values.get("lang", "en")
    speech_language = "ta-IN" if language == "ta" else "en-IN"
    intro = (
        "வணக்கம். இது LexiAssist சட்ட உதவி குரல் மாதிரி. உங்கள் சட்ட பிரச்சினையை சுருக்கமாக சொல்லுங்கள்."
        if language == "ta"
        else "Hello. This is the LexiAssist legal guidance voice prototype. Please describe your legal issue briefly."
    )
    retry = (
        "உங்கள் குரல் தெளிவாக கேட்கவில்லை. தயவுசெய்து மீண்டும் அழைக்கவும். நன்றி."
        if language == "ta"
        else "I could not hear the issue clearly. Please call again. Thank you."
    )

    action_url = url_for("voice_process", _external=False, lang=language)
    body = (
        '<?xml version="1.0" encoding="UTF-8"?>'
        "<Response>"
        f'<Gather input="speech" action="{escape(action_url)}" method="POST" '
        f'language="{escape(speech_language)}" speechTimeout="auto" timeout="6">'
        f"{say_xml(intro, speech_language)}"
        "</Gather>"
        f"{say_xml(retry, speech_language)}"
        "</Response>"
    )
    return twiml_response(body)


@app.route("/voice/process", methods=["GET", "POST"])
def voice_process():
    language = request.values.get("lang", "en")
    speech = request.values.get("SpeechResult", "").strip()
    if not speech:
        speech = "general legal help"

    guidance = build_voice_guidance(speech, language)
    body = (
        '<?xml version="1.0" encoding="UTF-8"?>'
        "<Response>"
        f"{say_xml(guidance['voice'], guidance['language'])}"
        "<Pause length=\"1\"/>"
        "</Response>"
    )
    return twiml_response(body)


@app.get("/health")
def health():
    return jsonify({"status": "ok", "service": "LexiAssist"})


if __name__ == "__main__":
    app.run(debug=True)
