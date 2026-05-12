from __future__ import annotations

from dataclasses import dataclass
from typing import Any


LEGAL_DISCLAIMER = {
    "en": (
        "LexiAssist is a first-step legal guidance prototype. It does not replace "
        "a lawyer, police station, court, or emergency service."
    ),
    "ta": (
        "LexiAssist ஒரு முதல் கட்ட சட்ட வழிகாட்டல் மாதிரி மட்டுமே. இது வழக்கறிஞர், "
        "காவல் நிலையம், நீதிமன்றம் அல்லது அவசர சேவைக்கு மாற்றாகாது."
    ),
}


COMMON_SUPPORT_LINKS = [
    {
        "label": "Find nearby police stations",
        "label_ta": "அருகிலுள்ள காவல் நிலையங்களை காண்க",
        "url": "https://www.google.com/maps/search/nearby+police+station",
        "type": "maps",
    },
    {
        "label": "Find District Legal Services Authority",
        "label_ta": "மாவட்ட சட்ட சேவை ஆணையத்தை காண்க",
        "url": "https://www.google.com/maps/search/District+Legal+Services+Authority+near+me",
        "type": "maps",
    },
    {
        "label": "NALSA free legal aid",
        "label_ta": "NALSA இலவச சட்ட உதவி",
        "url": "https://nalsa.gov.in/",
        "type": "official",
    },
]


DATA_SOURCES = [
    {
        "name": "Emergency Response Support System",
        "description": "Pan-India emergency number 112 for police, fire, health, women and child support.",
        "url": "https://112.gov.in/",
    },
    {
        "name": "National Legal Services Authority",
        "description": "Free legal aid and national legal aid helpline 15100.",
        "url": "https://nalsa.gov.in/promoting-inclusive-legal-system/",
    },
    {
        "name": "National Consumer Helpline",
        "description": "Consumer grievance registration through 1915 / 1800-11-4000 and online portal.",
        "url": "https://consumerhelpline.gov.in/public/contact",
    },
    {
        "name": "India Code",
        "description": "Official repository for Indian central laws used in the prototype dataset.",
        "url": "https://www.indiacode.nic.in/",
    },
    {
        "name": "National Government Services Portal",
        "description": "Official online complaint and government service directory links.",
        "url": "https://services.india.gov.in/",
    },
]


@dataclass(frozen=True)
class LegalDomain:
    key: str
    label: dict[str, str]
    icon: str
    keywords: dict[str, list[str]]
    law_name: dict[str, str]
    explanation: dict[str, str]
    steps: dict[str, list[str]]
    helplines: list[dict[str, str]]
    support_links: list[dict[str, str]]
    complaint: dict[str, str]
    safety_note: dict[str, str]


DOMAINS: list[LegalDomain] = [
    LegalDomain(
        key="women",
        label={"en": "Women-related issue", "ta": "பெண்கள் தொடர்பான பிரச்சினை"},
        icon="shield-heart",
        keywords={
            "en": [
                "domestic violence",
                "dowry",
                "harassment",
                "stalking",
                "abuse",
                "assault",
                "husband",
                "in-laws",
                "workplace harassment",
                "sexual harassment",
                "office harassment",
                "office",
                "workplace",
                "boss",
                "manager",
                "hr",
                "colleague",
                "coworker",
                "supervisor",
                "internal committee",
                "local committee",
                "posh",
                "unwanted comments",
                "unwanted touch",
                "promotion",
                "salary",
                "staring",
                "jokes",
                "retaliation",
                "transfer",
                "threat",
                "blackmail",
                "eve teasing",
                "women",
                "woman",
                "wife",
                "violence",
            ],
            "ta": [
                "பெண்",
                "பெண்கள்",
                "குடும்ப வன்முறை",
                "வரதட்சணை",
                "தொந்தரவு",
                "பாலியல்",
                "மிரட்டல்",
                "மிரட்டு",
                "மிரட்டுகிறார்",
                "தாக்குதல்",
                "கணவர்",
                "மாமியார்",
                "பின்தொடர்தல்",
                "அலுவலக தொந்தரவு",
                "பிளாக்மெயில்",
            ],
        },
        law_name={
            "en": (
                "Protection of Women from Domestic Violence Act, 2005; POSH Act, 2013; "
                "Dowry Prohibition Act, 1961; Bharatiya Nyaya Sanhita, 2023 where a crime is involved"
            ),
            "ta": (
                "பெண்களை குடும்ப வன்முறையிலிருந்து பாதுகாக்கும் சட்டம், 2005; POSH சட்டம், 2013; "
                "வரதட்சணைத் தடுப்பு சட்டம், 1961; குற்றம் உள்ள இடங்களில் Bharatiya Nyaya Sanhita, 2023"
            ),
        },
        explanation={
            "en": (
                "If a woman is facing violence, threats, dowry pressure, stalking, or sexual harassment, "
                "the law can help her seek protection, medical support, safe shelter, maintenance, and action "
                "against the wrongdoer. If there is immediate danger, emergency help must come first."
            ),
            "ta": (
                "ஒரு பெண் வன்முறை, மிரட்டல், வரதட்சணை அழுத்தம், பின்தொடர்தல் அல்லது பாலியல் தொந்தரவை சந்தித்தால், "
                "சட்டம் பாதுகாப்பு, மருத்துவ உதவி, பாதுகாப்பான தங்குமிடம், பராமரிப்பு தொகை மற்றும் குற்றம் செய்தவருக்கு "
                "எதிரான நடவடிக்கைக்கு உதவும். உடனடி ஆபத்து இருந்தால் முதலில் அவசர உதவியை பெற வேண்டும்."
            ),
        },
        steps={
            "en": [
                "If you are unsafe now, call 112 or go to the nearest police station immediately.",
                "Write down what happened with dates, places, names, phone numbers, photos, messages, or medical records.",
                "Speak to a trusted family member, local women help desk, protection officer, or District Legal Services Authority.",
                "For domestic violence, ask about a protection order, residence order, medical help, and maintenance support.",
                "For workplace sexual harassment, file a written complaint with the Internal Committee or Local Committee.",
                "Do not delete threatening messages, call records, photos, or payment demands.",
            ],
            "ta": [
                "இப்போது பாதுகாப்பாக இல்லை என்றால் உடனே 112-க்கு அழைக்கவும் அல்லது அருகிலுள்ள காவல் நிலையத்திற்கு செல்லவும்.",
                "நடைந்த விஷயத்தை தேதி, இடம், பெயர்கள், தொலைபேசி எண்கள், புகைப்படங்கள், செய்திகள் அல்லது மருத்துவ பதிவுகளுடன் பதிவு செய்யவும்.",
                "நம்பகமான குடும்ப உறுப்பினர், பெண்கள் உதவி மையம், பாதுகாப்பு அலுவலர் அல்லது மாவட்ட சட்ட சேவை ஆணையத்தை அணுகவும்.",
                "குடும்ப வன்முறைக்கு பாதுகாப்பு உத்தரவு, வசிப்பிட உத்தரவு, மருத்துவ உதவி மற்றும் பராமரிப்பு தொகை பற்றி கேட்கவும்.",
                "வேலை இட பாலியல் தொந்தரவுக்கு Internal Committee அல்லது Local Committee-க்கு எழுத்து மூலம் புகார் கொடுக்கவும்.",
                "மிரட்டல் செய்திகள், அழைப்பு பதிவுகள், புகைப்படங்கள் அல்லது பணம் கேட்கும் ஆதாரங்களை அழிக்க வேண்டாம்.",
            ],
        },
        helplines=[
            {"name": "Emergency Response Support System", "number": "112"},
            {"name": "Women Helpline", "number": "181"},
            {"name": "NALSA Free Legal Aid", "number": "15100"},
            {"name": "National Commission for Women Helpline", "number": "7827170170"},
        ],
        support_links=[
            *COMMON_SUPPORT_LINKS,
            {
                "label": "National Commission for Women online complaint",
                "label_ta": "தேசிய மகளிர் ஆணைய ஆன்லைன் புகார்",
                "url": "https://ncwapps.nic.in/onlinecomplaintsv2/",
                "type": "official",
            },
            {
                "label": "Report cyber crimes against women and children",
                "label_ta": "பெண்கள்/குழந்தைகள் மீதான இணைய குற்றங்களை புகாரளிக்க",
                "url": "https://cybercrime.gov.in/",
                "type": "official",
            },
        ],
        complaint={
            "label": "File Legal Complaint",
            "label_ta": "சட்ட புகார் அளிக்க",
            "url": "https://ncwapps.nic.in/onlinecomplaintsv2/",
        },
        safety_note={
            "en": "If violence or threat is happening right now, call 112 before using this app.",
            "ta": "வன்முறை அல்லது மிரட்டல் இப்போது நடக்கிறதெனில், இந்த பயன்பாட்டை விட முன் 112-க்கு அழைக்கவும்.",
        },
    ),
    LegalDomain(
        key="consumer",
        label={"en": "Consumer complaint", "ta": "நுகர்வோர் புகார்"},
        icon="receipt-text",
        keywords={
            "en": [
                "refund",
                "defective",
                "warranty",
                "replacement",
                "consumer",
                "shop",
                "seller",
                "online order",
                "delivery",
                "service center",
                "bill",
                "invoice",
                "fraud product",
                "fake product",
                "overcharged",
                "not working",
                "ecommerce",
                "e-commerce",
                "return",
                "cancelled",
            ],
            "ta": [
                "திருப்பித் தொகை",
                "பணம் திரும்ப",
                "குறைபாடு",
                "உத்தரவாதம்",
                "நுகர்வோர்",
                "கடை",
                "விற்பனையாளர்",
                "ஆன்லைன் ஆர்டர்",
                "ஆர்டர்",
                "டெலிவரி",
                "பில்",
                "ரசீது",
                "போலி பொருள்",
                "அதிக கட்டணம்",
                "வேலை செய்யவில்லை",
                "மாற்று",
                "ரீஃபண்ட்",
            ],
        },
        law_name={
            "en": "Consumer Protection Act, 2019",
            "ta": "நுகர்வோர் பாதுகாப்பு சட்டம், 2019",
        },
        explanation={
            "en": (
                "A consumer can ask for repair, replacement, refund, compensation, or correction when a product or service is "
                "defective, unfairly sold, delayed, overcharged, or different from what was promised. Start with written proof "
                "and a complaint to the seller, then escalate to the National Consumer Helpline or Consumer Commission."
            ),
            "ta": (
                "ஒரு பொருள் அல்லது சேவை குறைபாடானது, தவறாக விற்கப்பட்டது, தாமதமானது, அதிக கட்டணம் வசூலிக்கப்பட்டது அல்லது "
                "வாக்குறுதியிலிருந்து மாறுபட்டது என்றால், பழுது பார்க்க, மாற்று, பணம் திரும்ப, இழப்பீடு அல்லது திருத்தம் கேட்கலாம். "
                "முதலில் ஆதாரங்களுடன் விற்பனையாளரிடம் எழுத்து மூலம் புகார் கொடுத்து, பின்னர் National Consumer Helpline அல்லது Consumer Commission-க்கு செல்லலாம்."
            ),
        },
        steps={
            "en": [
                "Keep the bill, order ID, warranty card, screenshots, delivery proof, and messages with the seller.",
                "Send a clear written complaint to the seller or company and ask for a deadline-based solution.",
                "If there is no response, register the grievance with the National Consumer Helpline.",
                "Track your docket number and save every response from the company.",
                "If the issue is still unresolved, approach the appropriate District, State, or National Consumer Commission.",
                "For online payment fraud or cyber fraud, also report through the cyber crime portal or call 1930 quickly.",
            ],
            "ta": [
                "பில், ஆர்டர் ஐடி, உத்தரவாத அட்டை, ஸ்கிரீன்ஷாட்கள், டெலிவரி ஆதாரம் மற்றும் விற்பனையாளருடன் நடந்த செய்திகள் அனைத்தையும் சேமிக்கவும்.",
                "விற்பனையாளர் அல்லது நிறுவனத்திற்கு தெளிவான எழுத்து புகார் அனுப்பி, காலக்கெடுவுடன் தீர்வு கேட்கவும்.",
                "பதில் இல்லை என்றால் National Consumer Helpline-ல் புகார் பதிவு செய்யவும்.",
                "கிடைக்கும் docket number-ஐ பதிவு செய்து, நிறுவனத்தின் ஒவ்வொரு பதிலையும் சேமிக்கவும்.",
                "இன்னும் தீர்வு கிடைக்கவில்லை என்றால் பொருத்தமான District, State அல்லது National Consumer Commission-ஐ அணுகவும்.",
                "ஆன்லைன் பண மோசடி அல்லது இணைய மோசடி என்றால் cyber crime portal-ல் புகார் செய்யவும் அல்லது விரைவாக 1930-க்கு அழைக்கவும்.",
            ],
        },
        helplines=[
            {"name": "National Consumer Helpline", "number": "1915"},
            {"name": "National Consumer Helpline alternate", "number": "1800-11-4000"},
            {"name": "Cyber Crime Helpline", "number": "1930"},
            {"name": "NALSA Free Legal Aid", "number": "15100"},
        ],
        support_links=[
            {
                "label": "Register consumer grievance",
                "label_ta": "நுகர்வோர் புகார் பதிவு செய்ய",
                "url": "https://consumerhelpline.gov.in/",
                "type": "official",
            },
            {
                "label": "Track consumer complaint",
                "label_ta": "நுகர்வோர் புகாரின் நிலையை அறிய",
                "url": "https://consumerhelpline.gov.in/user/track-complaint.php",
                "type": "official",
            },
            {
                "label": "Find nearby consumer court",
                "label_ta": "அருகிலுள்ள நுகர்வோர் நீதிமன்றத்தை காண்க",
                "url": "https://www.google.com/maps/search/consumer+commission+near+me",
                "type": "maps",
            },
            *COMMON_SUPPORT_LINKS[1:],
        ],
        complaint={
            "label": "File Legal Complaint",
            "label_ta": "சட்ட புகார் அளிக்க",
            "url": "https://consumerhelpline.gov.in/",
        },
        safety_note={
            "en": "For bank or UPI fraud, call 1930 immediately and inform your bank.",
            "ta": "வங்கி அல்லது UPI மோசடி என்றால் உடனே 1930-க்கு அழைத்து உங்கள் வங்கிக்கும் தெரிவிக்கவும்.",
        },
    ),
    LegalDomain(
        key="property",
        label={"en": "Property dispute", "ta": "சொத்து தகராறு"},
        icon="landmark",
        keywords={
            "en": [
                "property",
                "land",
                "house",
                "tenant",
                "rent",
                "lease",
                "patta",
                "document",
                "registration",
                "encroachment",
                "boundary",
                "partition",
                "inheritance",
                "title",
                "sale deed",
                "agreement",
                "possession",
                "eviction",
                "ancestral",
            ],
            "ta": [
                "சொத்து",
                "நிலம்",
                "நில",
                "வீடு",
                "வாடகை",
                "குத்தகை",
                "பட்டா",
                "ஆவணம்",
                "பதிவு",
                "ஆக்கிரமிப்பு",
                "ஆக்கிரமி",
                "எல்லை",
                "பிரிவு",
                "பரம்பரை",
                "உரிமை",
                "விற்பனை பத்திரம்",
                "ஒப்பந்தம்",
                "கைப்பற்றல்",
                "வெளியேற்றம்",
            ],
        },
        law_name={
            "en": "Transfer of Property Act, 1882; Registration Act, 1908; Specific Relief Act, 1963; state land and tenancy rules",
            "ta": "சொத்து மாற்றுச் சட்டம், 1882; பதிவு சட்டம், 1908; Specific Relief Act, 1963; மாநில நிலம் மற்றும் வாடகை விதிகள்",
        },
        explanation={
            "en": (
                "Property disputes usually depend on documents, possession, boundaries, inheritance, sale agreements, or tenancy terms. "
                "The first step is to protect documents and verify records. Police may help when there is trespass, threat, forgery, "
                "or violence, but ownership disputes usually need revenue authorities, mediation, or civil court."
            ),
            "ta": (
                "சொத்து தகராறுகள் பொதுவாக ஆவணங்கள், கைப்பற்றல், எல்லைகள், பரம்பரை உரிமை, விற்பனை ஒப்பந்தம் அல்லது வாடகை நிபந்தனைகள் மீது சார்ந்திருக்கும். "
                "முதலில் ஆவணங்களை பாதுகாத்து பதிவுகளை சரிபார்க்க வேண்டும். அத்துமீறல், மிரட்டல், போலி ஆவணம் அல்லது வன்முறை இருந்தால் காவல்துறை உதவும்; "
                "ஆனால் உரிமை தகராறு பொதுவாக வருவாய் அலுவலகம், சமரசம் அல்லது சிவில் நீதிமன்றத்தில் தீர்க்கப்படும்."
            ),
        },
        steps={
            "en": [
                "Collect sale deed, patta/chitta/adangal, tax receipts, electricity bills, rental agreement, survey sketch, and notices.",
                "Check whether the property records match your name, survey number, boundaries, and extent.",
                "If there is threat, trespass, locked access, or violence, contact the nearest police station or call 112.",
                "For record correction, mutation, patta, or boundary survey, approach the local revenue office or land records office.",
                "For ownership, partition, injunction, eviction, or agreement disputes, consult a civil lawyer or District Legal Services Authority.",
                "Avoid signing settlement papers or handing over original documents without legal advice.",
            ],
            "ta": [
                "விற்பனை பத்திரம், பட்டா/சிட்டா/அடங்கல், வரி ரசீதுகள், மின் கட்டண பில், வாடகை ஒப்பந்தம், சர்வே வரைபடம் மற்றும் நோட்டீஸ்களை சேகரிக்கவும்.",
                "சொத்து பதிவுகளில் பெயர், சர்வே எண், எல்லை மற்றும் அளவு சரியாக உள்ளதா என்று சரிபார்க்கவும்.",
                "மிரட்டல், அத்துமீறல், வழி மறியல் அல்லது வன்முறை இருந்தால் அருகிலுள்ள காவல் நிலையம் அல்லது 112-ஐ அணுகவும்.",
                "பதிவு திருத்தம், mutation, பட்டா அல்லது எல்லை சர்வேக்கு உள்ளூர் வருவாய் அலுவலகம் அல்லது நில பதிவுத்துறையை அணுகவும்.",
                "உரிமை, பிரிவு, injunction, வெளியேற்றம் அல்லது ஒப்பந்த தகராறுகளுக்கு சிவில் வழக்கறிஞர் அல்லது மாவட்ட சட்ட சேவை ஆணையத்தை அணுகவும்.",
                "சட்ட ஆலோசனை இல்லாமல் சமரச ஆவணங்களில் கையெழுத்திடாதீர்கள் அல்லது அசல் ஆவணங்களை ஒப்படைக்காதீர்கள்.",
            ],
        },
        helplines=[
            {"name": "Emergency Response Support System", "number": "112"},
            {"name": "NALSA Free Legal Aid", "number": "15100"},
            {"name": "Tamil Nadu State Legal Services Authority", "number": "1800 4252 441"},
        ],
        support_links=[
            *COMMON_SUPPORT_LINKS,
            {
                "label": "Find nearby sub-registrar office",
                "label_ta": "அருகிலுள்ள சப்-ரெஜிஸ்ட்ரார் அலுவலகத்தை காண்க",
                "url": "https://www.google.com/maps/search/sub+registrar+office+near+me",
                "type": "maps",
            },
            {
                "label": "Find nearby revenue office",
                "label_ta": "அருகிலுள்ள வருவாய் அலுவலகத்தை காண்க",
                "url": "https://www.google.com/maps/search/revenue+office+near+me",
                "type": "maps",
            },
        ],
        complaint={
            "label": "File Legal Complaint",
            "label_ta": "சட்ட புகார் அளிக்க",
            "url": "https://www.google.com/maps/search/nearest+police+station",
        },
        safety_note={
            "en": "For forceful occupation, threats, or violence, call 112 or visit a police station first.",
            "ta": "வலுக்கட்டாய கைப்பற்றல், மிரட்டல் அல்லது வன்முறை இருந்தால் முதலில் 112-க்கு அழைக்கவும் அல்லது காவல் நிலையத்திற்கு செல்லவும்.",
        },
    ),
]


WOMEN_WORKPLACE_FAQS: list[dict[str, Any]] = [
    {
        "id": "workplace_general",
        "question": "I am being harassed in my office. What should I do?",
        "keywords": ["harassed in my office", "office harassment", "workplace harassment", "harassed at work", "being harassed", "office"],
        "answer": (
            "Workplace harassment against a woman may come under the POSH Act, 2013. If the behaviour is sexual in nature, "
            "unwelcome, repeated, threatening, or making the workplace unsafe, you can make a written complaint to the Internal "
            "Committee at your workplace. If your office does not have one, approach the Local Committee through the district administration."
        ),
        "steps": [
            "Write down each incident with date, time, place, names, and what was said or done.",
            "Save messages, emails, call logs, screenshots, CCTV references, witness names, and HR communication.",
            "Submit a written complaint to the Internal Committee or HR asking them to forward it to the committee.",
            "If you feel unsafe or there is assault, stalking, or threat, call 112 or go to the nearest police station.",
        ],
    },
    {
        "id": "unwanted_comments",
        "question": "My boss or colleague makes unwanted comments, jokes, or messages. Is it harassment?",
        "keywords": ["unwanted comments", "dirty jokes", "sexual jokes", "messages", "whatsapp", "boss comments", "colleague comments"],
        "answer": (
            "Unwelcome sexual comments, jokes, messages, gestures, or repeated personal remarks can be treated as sexual harassment "
            "when they make you uncomfortable or create a hostile workplace. You do not have to tolerate it just because it is called a joke."
        ),
        "steps": [
            "Save screenshots, emails, chat messages, call details, and dates of verbal comments.",
            "Tell the person clearly to stop if it feels safe to do so.",
            "Report it in writing to the Internal Committee, HR, or a trusted senior.",
            "Ask for written acknowledgement of your complaint.",
        ],
    },
    {
        "id": "unwanted_touch",
        "question": "Someone at work touched me without permission. What can I do?",
        "keywords": ["touched me", "unwanted touch", "physical touch", "grabbed", "hugged", "held my hand", "assault"],
        "answer": (
            "Unwanted physical contact can be a serious workplace harassment issue and may also be a criminal offence depending on the facts. "
            "Your safety comes first. You can complain to the Internal Committee and contact police if there was force, assault, threat, or fear."
        ),
        "steps": [
            "Move to a safe place and contact someone you trust.",
            "Write the incident details immediately while your memory is fresh.",
            "Preserve CCTV location details, witness names, messages, and any medical record if needed.",
            "File a complaint with the Internal Committee and call 112 if there is immediate danger.",
        ],
    },
    {
        "id": "quid_pro_quo",
        "question": "My manager is asking for personal favors for promotion, salary, or job safety.",
        "keywords": ["promotion", "salary", "personal favor", "job safety", "favour", "quid pro quo", "manager asking", "boss asking"],
        "answer": (
            "Demanding personal or sexual favours in exchange for promotion, salary, transfer, marks, contract renewal, or job security is a serious "
            "form of workplace sexual harassment. This should be recorded and reported to the Internal Committee."
        ),
        "steps": [
            "Do not agree to private meetings that make you unsafe.",
            "Save messages, call records, meeting invites, performance notes, and any proof of pressure.",
            "Write a complaint describing what was demanded and what benefit or threat was attached.",
            "Ask the committee for interim protection such as change of reporting manager or work arrangement.",
        ],
    },
    {
        "id": "hr_ignored",
        "question": "HR is ignoring my harassment complaint. What should I do next?",
        "keywords": ["hr ignoring", "hr not helping", "no response", "complaint ignored", "company ignored", "hr refused"],
        "answer": (
            "If HR ignores the complaint, ask for the Internal Committee details in writing. Under the POSH framework, complaints should be handled "
            "by the committee, not informally buried. Keep proof that you reported it."
        ),
        "steps": [
            "Send a polite follow-up email asking for the Internal Committee contact and complaint acknowledgement.",
            "Keep copies of all HR emails and dates of verbal meetings.",
            "If the workplace does not act, approach the Local Committee or District Legal Services Authority.",
            "For threats or assault, contact police separately.",
        ],
    },
    {
        "id": "no_internal_committee",
        "question": "My company does not have an Internal Committee. Where can I complain?",
        "keywords": ["no internal committee", "no ic", "no posh committee", "company no committee", "internal complaints committee"],
        "answer": (
            "If the workplace has no Internal Committee, you can approach the Local Committee set up at the district level. Small workplaces and cases "
            "where the complaint is against the employer can also go to the Local Committee."
        ),
        "steps": [
            "Ask HR in writing whether an Internal Committee exists.",
            "Find the District Officer, Local Committee, or Women and Child Development office near you.",
            "Carry a written complaint and copies of proof.",
            "You can also seek help from NALSA free legal aid at 15100.",
        ],
    },
    {
        "id": "evidence",
        "question": "What proof should I collect for an office harassment complaint?",
        "keywords": ["proof", "evidence", "screenshots", "witness", "what proof", "collect"],
        "answer": (
            "You can use many forms of proof: messages, emails, call logs, calendar invites, photos, CCTV location details, witness names, medical papers, "
            "or notes written soon after the incident. Even if you do not have perfect proof, you can still explain the facts clearly."
        ),
        "steps": [
            "Create a timeline with dates, places, people present, and exact words or actions.",
            "Save digital proof in more than one safe place.",
            "Write witness names and what they may have seen or heard.",
            "Do not edit or delete original messages.",
        ],
    },
    {
        "id": "outside_office",
        "question": "Can I complain if harassment happened during travel, office party, or online work chat?",
        "keywords": ["office party", "travel", "cab", "online meeting", "work chat", "outside office", "work trip"],
        "answer": (
            "Yes, a workplace can include work-related travel, office events, online meetings, client locations, transport arranged by the employer, "
            "and work communication channels. If the incident is linked to work, you can still report it."
        ),
        "steps": [
            "Mention how the incident was connected to work.",
            "Save travel details, event invites, chat links, emails, and witness names.",
            "File the complaint with the Internal Committee or Local Committee.",
            "If there was physical danger, call 112 or contact police.",
        ],
    },
    {
        "id": "time_limit",
        "question": "What is the time limit to file a POSH complaint?",
        "keywords": ["time limit", "deadline", "three months", "3 months", "late complaint", "delay"],
        "answer": (
            "A POSH complaint is generally made within 3 months from the incident. If there were multiple incidents, count from the last incident. "
            "The committee may extend time when there is a valid reason for delay."
        ),
        "steps": [
            "File as early as possible.",
            "If delayed, explain the reason clearly in the complaint.",
            "Attach proof that shows continuing harassment if it happened repeatedly.",
            "Ask a legal aid authority or lawyer if you are unsure about limitation.",
        ],
    },
    {
        "id": "confidentiality",
        "question": "Will my name and complaint be kept confidential?",
        "keywords": ["confidential", "privacy", "identity", "name revealed", "secret", "leak"],
        "answer": (
            "POSH complaints are expected to be handled confidentially. Your identity, complaint details, witness details, and inquiry material should not "
            "be casually shared in the office. If people are spreading your complaint, record it and inform the committee."
        ),
        "steps": [
            "Mark your complaint as confidential.",
            "Share details only with the committee, trusted support people, or legal authorities.",
            "Document any gossip, threats, or leaks after filing.",
            "Ask the committee in writing to protect confidentiality.",
        ],
    },
    {
        "id": "retaliation",
        "question": "Can my company punish, transfer, or fire me for complaining?",
        "keywords": ["fire me", "terminate", "transfer me", "retaliation", "punish", "demotion", "bad appraisal"],
        "answer": (
            "Punishing a complainant for reporting harassment can be treated as retaliation. Keep records of sudden transfer, demotion, bad appraisal, "
            "salary issue, workload change, or threats after your complaint."
        ),
        "steps": [
            "Save proof of your complaint date and any action taken against you after it.",
            "Write to the committee that you fear retaliation.",
            "Ask for interim protection while the inquiry is pending.",
            "Contact legal aid or a lawyer if your job is threatened.",
        ],
    },
    {
        "id": "interim_relief",
        "question": "Can I ask for leave, transfer, or protection during the inquiry?",
        "keywords": ["leave", "transfer", "protection", "interim relief", "change team", "reporting manager"],
        "answer": (
            "You can request temporary support during the inquiry, such as change of reporting manager, work location, leave, or directions that the accused "
            "should not contact you. Ask for it in writing and explain why it is needed for safety or mental peace."
        ),
        "steps": [
            "State the specific protection you need.",
            "Explain the risk or difficulty in continuing regular work.",
            "Ask the committee or employer to confirm the arrangement in writing.",
            "Keep proof if the accused continues contact.",
        ],
    },
    {
        "id": "police_or_committee",
        "question": "Should I go to police or only complain to the Internal Committee?",
        "keywords": ["police or committee", "police", "fir", "criminal", "only committee", "where to complain"],
        "answer": (
            "The Internal Committee handles workplace action under POSH. Police should be contacted immediately when there is assault, stalking, threats, "
            "blackmail, force, or any immediate danger. In serious cases, both routes may be needed."
        ),
        "steps": [
            "Call 112 if there is immediate danger.",
            "Use the Internal Committee for workplace inquiry and employer action.",
            "Use police for criminal offences, threats, or physical safety.",
            "Keep copies of both complaints and acknowledgement numbers.",
        ],
    },
    {
        "id": "senior_accused",
        "question": "What if the accused person is my boss, owner, or a senior manager?",
        "keywords": ["owner", "senior manager", "boss", "ceo", "founder", "employer accused", "reporting manager"],
        "answer": (
            "A complaint can still be made even if the accused is senior. If you cannot safely complain internally, or the complaint is against the employer, "
            "approach the Local Committee or seek legal aid support."
        ),
        "steps": [
            "Avoid private confrontation if it can affect your safety or job.",
            "Preserve proof and write a factual complaint.",
            "Ask for the Internal Committee details, or approach the Local Committee if internal reporting is unsafe.",
            "Seek help from NALSA, District Legal Services Authority, or a lawyer.",
        ],
    },
    {
        "id": "write_complaint",
        "question": "How should I write an office harassment complaint?",
        "keywords": ["write complaint", "format", "complaint letter", "draft complaint", "how to complain"],
        "answer": (
            "Write the complaint in simple language. Mention who harassed you, what happened, when and where it happened, who may have seen it, what proof "
            "you have, and what help you need. Ask for acknowledgement after submitting it."
        ),
        "steps": [
            "Start with your name, department, contact, and the accused person's name/designation.",
            "Describe incidents in date order with facts, not long arguments.",
            "List attached proof and witness names.",
            "End by asking for POSH inquiry, confidentiality, and interim protection if needed.",
        ],
    },
]


FALLBACK = {
    "domain": {"en": "General legal guidance", "ta": "பொது சட்ட வழிகாட்டல்"},
    "law_name": {
        "en": "NALSA free legal aid and relevant local law",
        "ta": "NALSA இலவச சட்ட உதவி மற்றும் பொருத்தமான உள்ளூர் சட்டம்",
    },
    "explanation": {
        "en": (
            "I could not confidently identify the domain from your message. Please add details such as what happened, "
            "where it happened, who is involved, and whether there is immediate danger."
        ),
        "ta": (
            "உங்கள் செய்தியிலிருந்து பிரச்சினை வகையை தெளிவாக கண்டறிய முடியவில்லை. என்ன நடந்தது, எங்கு நடந்தது, யார் சம்பந்தப்பட்டுள்ளனர், "
            "உடனடி ஆபத்து உள்ளதா போன்ற விவரங்களைச் சேர்க்கவும்."
        ),
    },
    "steps": {
        "en": [
            "Write the facts in simple order with dates, places, names, and documents.",
            "Keep copies of messages, photos, bills, records, notices, or medical papers.",
            "If there is emergency danger, call 112 immediately.",
            "For free legal advice, call NALSA at 15100 or visit the nearest District Legal Services Authority.",
        ],
        "ta": [
            "தேதி, இடம், பெயர்கள் மற்றும் ஆவணங்களுடன் சம்பவங்களை எளிய வரிசையில் எழுதுங்கள்.",
            "செய்திகள், புகைப்படங்கள், பில், பதிவுகள், நோட்டீஸ் அல்லது மருத்துவ ஆவணங்களின் நகல்களை வைத்திருக்கவும்.",
            "அவசர ஆபத்து இருந்தால் உடனே 112-க்கு அழைக்கவும்.",
            "இலவச சட்ட ஆலோசனைக்கு NALSA 15100-க்கு அழைக்கவும் அல்லது அருகிலுள்ள மாவட்ட சட்ட சேவை ஆணையத்தை அணுகவும்.",
        ],
    },
}


def detect_language(message: str, requested_language: str | None = None) -> str:
    if requested_language in {"en", "ta"}:
        return requested_language

    for char in message:
        if "\u0b80" <= char <= "\u0bff":
            return "ta"
    return "en"


def _score_domain(message: str, domain: LegalDomain) -> tuple[int, list[str]]:
    normalized = message.casefold()
    matched: list[str] = []
    score = 0

    for keywords in domain.keywords.values():
        for keyword in keywords:
            if keyword.casefold() in normalized:
                matched.append(keyword)
                score += 3 if " " in keyword else 1

    return score, matched[:6]


def _localized_links(links: list[dict[str, str]], language: str) -> list[dict[str, str]]:
    localized: list[dict[str, str]] = []
    for link in links:
        localized.append(
            {
                "label": link.get("label_ta") if language == "ta" else link.get("label"),
                "url": link["url"],
                "type": link.get("type", "official"),
            }
        )
    return localized


def _domain_to_response(
    domain: LegalDomain,
    language: str,
    score: int,
    matched_keywords: list[str],
) -> dict[str, Any]:
    return {
        "matched": True,
        "domainKey": domain.key,
        "domain": domain.label[language],
        "icon": domain.icon,
        "confidence": min(98, 55 + (score * 8)),
        "matchedKeywords": matched_keywords,
        "lawName": domain.law_name[language],
        "explanation": domain.explanation[language],
        "steps": domain.steps[language],
        "helplines": domain.helplines,
        "supportLinks": _localized_links(domain.support_links, language),
        "complaint": {
            "label": domain.complaint["label_ta"] if language == "ta" else domain.complaint["label"],
            "url": domain.complaint["url"],
        },
        "safetyNote": domain.safety_note[language],
        "disclaimer": LEGAL_DISCLAIMER[language],
        "language": language,
    }


def _score_workplace_faq(message: str, faq: dict[str, Any]) -> tuple[int, list[str]]:
    normalized = message.casefold()
    matched: list[str] = []
    score = 0

    for keyword in faq["keywords"]:
        if keyword.casefold() in normalized:
            matched.append(keyword)
            score += 4 if " " in keyword else 2

    question_terms = [
        term.strip("?.!,")
        for term in faq["question"].casefold().split()
        if len(term.strip("?.!,")) > 4
    ]
    for term in question_terms:
        if term in normalized:
            score += 1

    return score, matched[:6]


def _best_workplace_faq(message: str) -> tuple[dict[str, Any] | None, int, list[str]]:
    scored = [(_score_workplace_faq(message, faq), faq) for faq in WOMEN_WORKPLACE_FAQS]
    scored.sort(key=lambda item: item[0][0], reverse=True)
    (score, matched_keywords), faq = scored[0]
    if score >= 4:
        return faq, score, matched_keywords
    return None, 0, []


def _workplace_faq_to_response(
    faq: dict[str, Any],
    language: str,
    score: int,
    matched_keywords: list[str],
) -> dict[str, Any]:
    women_domain = next(domain for domain in DOMAINS if domain.key == "women")
    law_name = "Sexual Harassment of Women at Workplace (Prevention, Prohibition and Redressal) Act, 2013 (POSH Act)"
    support_links = [
        *women_domain.support_links,
        {
            "label": "Find Local Committee or Women and Child Development office",
            "label_ta": "Local Committee அல்லது Women and Child Development அலுவலகத்தை காண்க",
            "url": "https://www.google.com/maps/search/Women+and+Child+Development+office+near+me",
            "type": "maps",
        },
    ]

    return {
        "matched": True,
        "domainKey": "women",
        "domain": women_domain.label[language],
        "icon": women_domain.icon,
        "confidence": min(98, 72 + (score * 4)),
        "matchedKeywords": matched_keywords,
        "lawName": law_name if language == "en" else women_domain.law_name[language],
        "faqId": faq["id"],
        "faqQuestion": faq["question"],
        "explanation": faq["answer"] if language == "en" else women_domain.explanation[language],
        "steps": faq["steps"] if language == "en" else women_domain.steps[language],
        "helplines": women_domain.helplines,
        "supportLinks": _localized_links(support_links, language),
        "complaint": {
            "label": women_domain.complaint["label_ta"] if language == "ta" else women_domain.complaint["label"],
            "url": women_domain.complaint["url"],
        },
        "safetyNote": (
            "If there is physical assault, stalking, blackmail, threat, or immediate danger, call 112 or visit the nearest police station."
            if language == "en"
            else women_domain.safety_note[language]
        ),
        "disclaimer": LEGAL_DISCLAIMER[language],
        "language": language,
    }


def get_workplace_faq_questions() -> list[str]:
    return [faq["question"] for faq in WOMEN_WORKPLACE_FAQS]


def match_legal_issue(message: str, language: str | None = None) -> dict[str, Any]:
    selected_language = detect_language(message, language)
    faq, faq_score, faq_keywords = _best_workplace_faq(message)
    if faq and selected_language == "en":
        return _workplace_faq_to_response(faq, selected_language, faq_score, faq_keywords)

    scored = [(_score_domain(message, domain), domain) for domain in DOMAINS]
    scored.sort(key=lambda item: item[0][0], reverse=True)
    (score, matched_keywords), top_domain = scored[0]

    if score > 0:
        return _domain_to_response(top_domain, selected_language, score, matched_keywords)

    return {
        "matched": False,
        "domainKey": "general",
        "domain": FALLBACK["domain"][selected_language],
        "icon": "scale",
        "confidence": 35,
        "matchedKeywords": [],
        "lawName": FALLBACK["law_name"][selected_language],
        "explanation": FALLBACK["explanation"][selected_language],
        "steps": FALLBACK["steps"][selected_language],
        "helplines": [
            {"name": "Emergency Response Support System", "number": "112"},
            {"name": "NALSA Free Legal Aid", "number": "15100"},
        ],
        "supportLinks": _localized_links(COMMON_SUPPORT_LINKS, selected_language),
        "complaint": {
            "label": "சட்ட புகார் அளிக்க" if selected_language == "ta" else "File Legal Complaint",
            "url": "https://www.google.com/maps/search/nearest+police+station",
        },
        "safetyNote": (
            "உடனடி ஆபத்து இருந்தால் 112-க்கு அழைக்கவும்."
            if selected_language == "ta"
            else "If there is immediate danger, call 112."
        ),
        "disclaimer": LEGAL_DISCLAIMER[selected_language],
        "language": selected_language,
    }


def build_voice_guidance(message: str, language: str | None = None) -> dict[str, str]:
    result = match_legal_issue(message, language)
    selected_language = result["language"]

    if selected_language == "ta":
        text = (
            f"நான் இதை {result['domain']} என்று புரிந்துகொண்டேன். "
            f"பொருந்தக்கூடிய சட்டம்: {result['lawName']}. "
            f"{result['explanation']} "
            f"முதல் படி: {result['steps'][0]} "
            f"இலவச சட்ட உதவிக்கு 15100-க்கு அழைக்கலாம். "
            "இது ஆரம்ப வழிகாட்டல் மட்டுமே. தயவுசெய்து வழக்கறிஞர் அல்லது அதிகாரப்பூர்வ உதவியை அணுகவும். நன்றி."
        )
        return {"language": "ta-IN", "voice": text}

    text = (
        f"I understand this as a {result['domain']}. "
        f"Relevant law: {result['lawName']}. "
        f"{result['explanation']} "
        f"First step: {result['steps'][0]} "
        "For free legal aid, call 15100. "
        "This is only first-step guidance. Please contact a lawyer or the proper authority. Thank you."
    )
    return {"language": "en-IN", "voice": text}
