const chatWindow = document.querySelector("#chatWindow");
const chatForm = document.querySelector("#chatForm");
const messageInput = document.querySelector("#messageInput");
const langButtons = document.querySelectorAll(".lang-btn");
const micButton = document.querySelector("#micButton");
const speakToggle = document.querySelector("#speakToggle");
const domainStatus = document.querySelector("#domainStatus");
const confidenceStatus = document.querySelector("#confidenceStatus");

let currentLanguage = "en";
let voiceOutput = true;
let recognition = null;
let isListening = false;
let lastSpokenText = "";

const labels = {
  en: {
    placeholder: "Type your legal problem here...",
    empty: "Please describe the issue first.",
    law: "Relevant law",
    explanation: "Simple explanation",
    steps: "Step-by-step guidance",
    helplines: "Helpline numbers",
    support: "Nearby support and official links",
    disclaimer: "Important note",
    confidence: "confidence",
    error: "I could not connect to the assistant. Please check the Flask server and try again.",
    userAvatar: "You",
  },
  ta: {
    placeholder: "உங்கள் சட்ட பிரச்சினையை இங்கே எழுதுங்கள்...",
    empty: "முதலில் பிரச்சினையை எழுதுங்கள்.",
    law: "பொருந்தக்கூடிய சட்டம்",
    explanation: "எளிய விளக்கம்",
    steps: "படிப்படியான வழிகாட்டல்",
    helplines: "உதவி எண்கள்",
    support: "அருகிலுள்ள உதவி மற்றும் அதிகாரப்பூர்வ இணைப்புகள்",
    disclaimer: "முக்கிய குறிப்பு",
    confidence: "நம்பிக்கை",
    error: "உதவியாளருடன் இணைக்க முடியவில்லை. Flask server இயங்குகிறதா என்று பார்த்து மீண்டும் முயற்சிக்கவும்.",
    userAvatar: "நீங்கள்",
  },
};

function refreshIcons() {
  if (window.lucide) {
    window.lucide.createIcons();
  }
}

function sanitize(text) {
  const element = document.createElement("div");
  element.textContent = text;
  return element.innerHTML;
}

function scrollToBottom() {
  chatWindow.scrollTop = chatWindow.scrollHeight;
}

function addMessage(role, content, options = {}) {
  const article = document.createElement("article");
  article.className = `message ${role === "user" ? "user-message" : "bot-message"} message-enter`;

  const avatar = document.createElement("div");
  avatar.className = "message-avatar";
  avatar.innerHTML = role === "user" ? '<i data-lucide="user-round"></i>' : '<i data-lucide="bot"></i>';

  const bubble = document.createElement("div");
  bubble.className = "bubble";
  if (options.html) {
    bubble.innerHTML = content;
  } else {
    bubble.textContent = content;
  }

  article.append(avatar, bubble);
  chatWindow.appendChild(article);
  refreshIcons();
  scrollToBottom();
  return article;
}

function addTypingMessage() {
  return addMessage(
    "bot",
    '<div class="typing" aria-label="LexiAssist is thinking"><span></span><span></span><span></span></div>',
    { html: true },
  );
}

function buildResponseHtml(result) {
  const t = labels[currentLanguage];
  const steps = result.steps
    .map((step, index) => `<li><span>${index + 1}</span><div>${sanitize(step)}</div></li>`)
    .join("");
  const helplines = result.helplines
    .map((item) => `<span class="helpline-pill">${sanitize(item.name)} <strong>${sanitize(item.number)}</strong></span>`)
    .join("");
  const links = result.supportLinks
    .map(
      (link) =>
        `<a class="response-link" href="${sanitize(link.url)}" target="_blank" rel="noreferrer">` +
        `<i data-lucide="${link.type === "maps" ? "map-pin" : "external-link"}"></i>` +
        `<span>${sanitize(link.label)}</span></a>`,
    )
    .join("");

  lastSpokenText = [
    result.domain,
    result.lawName,
    result.explanation,
    result.steps.slice(0, 3).join(" "),
    result.safetyNote,
    result.disclaimer,
  ].join(". ");

  return `
    <div class="response-card">
      <div class="response-top">
        <span class="domain-badge"><i data-lucide="${sanitize(result.icon)}"></i>${sanitize(result.domain)}</span>
        <span class="confidence-badge">${Math.round(result.confidence)}% ${sanitize(t.confidence)}</span>
      </div>
      <div class="law-box">
        <h3>${sanitize(t.law)}</h3>
        <p>${sanitize(result.lawName)}</p>
      </div>
      <div>
        <h3>${sanitize(t.explanation)}</h3>
        <p>${sanitize(result.explanation)}</p>
      </div>
      <div>
        <h3>${sanitize(t.steps)}</h3>
        <ol class="step-list">${steps}</ol>
      </div>
      <div>
        <h3>${sanitize(t.helplines)}</h3>
        <div class="helpline-list">${helplines}</div>
      </div>
      <div>
        <h3>${sanitize(t.support)}</h3>
        <div class="response-links">${links}</div>
      </div>
      <div class="safety-box">${sanitize(result.safetyNote)}</div>
      <a class="complaint-btn" href="${sanitize(result.complaint.url)}" target="_blank" rel="noreferrer">
        <span>${sanitize(result.complaint.label)}</span>
        <i data-lucide="file-pen-line"></i>
      </a>
      <div class="disclaimer-box"><strong>${sanitize(t.disclaimer)}:</strong> ${sanitize(result.disclaimer)}</div>
    </div>
  `;
}

function updateStatus(result) {
  domainStatus.textContent = result.domain;
  confidenceStatus.textContent = `${Math.round(result.confidence)}% ${labels[currentLanguage].confidence}`;
}

function speak(text) {
  if (!voiceOutput || !("speechSynthesis" in window)) {
    return;
  }

  window.speechSynthesis.cancel();
  const utterance = new SpeechSynthesisUtterance(text);
  utterance.lang = currentLanguage === "ta" ? "ta-IN" : "en-IN";
  utterance.rate = currentLanguage === "ta" ? 0.9 : 0.95;
  window.speechSynthesis.speak(utterance);
}

async function sendMessage(rawMessage) {
  const message = rawMessage.trim();
  if (!message) {
    messageInput.focus();
    return;
  }

  addMessage("user", message);
  messageInput.value = "";
  const typing = addTypingMessage();

  try {
    const response = await fetch("/api/legal-assist", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message, language: currentLanguage }),
    });

    if (!response.ok) {
      throw new Error("Assistant request failed");
    }

    const result = await response.json();
    typing.remove();
    addMessage("bot", buildResponseHtml(result), { html: true });
    updateStatus(result);
    speak(lastSpokenText);
  } catch (error) {
    typing.remove();
    addMessage("bot", labels[currentLanguage].error);
  }
}

function setLanguage(language) {
  currentLanguage = language;
  langButtons.forEach((button) => {
    button.classList.toggle("active", button.dataset.lang === language);
  });
  messageInput.placeholder = labels[language].placeholder;
  if (recognition) {
    recognition.lang = language === "ta" ? "ta-IN" : "en-IN";
  }
}

function setupSpeechRecognition() {
  const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
  if (!SpeechRecognition) {
    micButton.disabled = true;
    micButton.title = "Speech recognition is not available in this browser";
    return;
  }

  recognition = new SpeechRecognition();
  recognition.continuous = false;
  recognition.interimResults = false;
  recognition.lang = "en-IN";

  recognition.addEventListener("start", () => {
    isListening = true;
    micButton.classList.add("active");
  });

  recognition.addEventListener("end", () => {
    isListening = false;
    micButton.classList.remove("active");
  });

  recognition.addEventListener("result", (event) => {
    const transcript = Array.from(event.results)
      .map((result) => result[0].transcript)
      .join(" ");
    messageInput.value = transcript;
    messageInput.focus();
  });
}

chatForm.addEventListener("submit", (event) => {
  event.preventDefault();
  sendMessage(messageInput.value);
});

document.querySelectorAll("[data-sample]").forEach((button) => {
  button.addEventListener("click", () => {
    const sample = button.dataset.sample || "";
    if (/[\u0B80-\u0BFF]/.test(sample)) {
      setLanguage("ta");
    }
    messageInput.value = sample;
    sendMessage(sample);
  });
});

langButtons.forEach((button) => {
  button.addEventListener("click", () => setLanguage(button.dataset.lang));
});

speakToggle.addEventListener("click", () => {
  voiceOutput = !voiceOutput;
  speakToggle.classList.toggle("active", voiceOutput);
  if (!voiceOutput && "speechSynthesis" in window) {
    window.speechSynthesis.cancel();
  }
});

micButton.addEventListener("click", () => {
  if (!recognition) {
    return;
  }

  if (isListening) {
    recognition.stop();
    return;
  }

  recognition.lang = currentLanguage === "ta" ? "ta-IN" : "en-IN";
  recognition.start();
});

messageInput.addEventListener("keydown", (event) => {
  if (event.key === "Enter" && !event.shiftKey) {
    event.preventDefault();
    chatForm.requestSubmit();
  }
});

setupSpeechRecognition();
refreshIcons();
