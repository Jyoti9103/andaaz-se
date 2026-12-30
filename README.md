<div align="center">

# 🍲 Andaaz Se

### Every Recipe Has a Story. Capture Yours.

**An AI-powered voice-to-recipe platform that transforms the way India preserves, shares, and discovers traditional cooking.**

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![AWS](https://img.shields.io/badge/AWS-Cloud%20Powered-FF9900?style=for-the-badge&logo=amazonaws&logoColor=white)](https://aws.amazon.com/)
[![AI](https://img.shields.io/badge/AI-Powered-purple?style=for-the-badge)](#)
[![Status](https://img.shields.io/badge/Status-In%20Development-orange?style=for-the-badge)](#)

<br>

**Because the best recipes aren't measured. They're felt. ❤️**

</div>

---

## 🌟 What is Andaaz Se?

"Thoda sa namak, ek chutki haldi, aur pyaar bhar ke..."

Indian cooking is full of expressions that cannot always be captured in traditional recipe books.

Our grandmothers rarely measured ingredients. They cooked using experience, intuition, and generations of knowledge.

But what happens when those recipes are forgotten?

**Andaaz Se is here to preserve them.**

It is an AI-powered cooking assistant that allows users to simply speak their cooking instructions. The platform processes their voice, converts it into text, and transforms those instructions into structured, easy-to-follow recipes.

Our goal is simple:

**Preserve traditional cooking knowledge, one voice recording at a time.**

---

## ✨ Key Features

🎙️ **Voice-Based Recipe Input**
- Record or upload cooking instructions.
- No need to type lengthy recipes.
- Designed for natural, conversational cooking instructions.

🤖 **AI-Powered Recipe Extraction**
- Converts unstructured cooking conversations into structured recipes.
- Identifies ingredients and cooking instructions.
- Organizes recipes into readable formats.

🇮🇳 **Preserving Indian Cooking Culture**
- Understands expressions like "andaaz se", "thoda sa", and "zarurat ke hisaab se".
- Preserves approximate quantities instead of forcing artificial measurements.
- Designed around the way Indian households actually cook.

📝 **Structured Recipe Generation**
- Recipe title
- Ingredients
- Quantities
- Preparation instructions

---

## ⚙️ How It Works

```text
       👩‍🍳 USER
          |
          v
   🎙️ Voice Recording
          |
          v
   📤 Audio Upload
          |
          v
   🧠 Speech Recognition
       (Whisper AI)
          |
          v
   📄 Transcribed Text
          |
          v
   🤖 AI Recipe Extraction
          |
          v
   🍲 Structured Recipe
          |
          v
   ❤️ Preserve & Share
```

### The Technology Behind It

1. **Audio Processing:** Accepts cooking-related voice recordings.
2. **Speech-to-Text:** Uses Faster-Whisper to convert audio into text.
3. **AI Processing:** Processes the transcription to identify recipe information.
4. **Recipe Structuring:** Organizes the extracted information into a structured format.
5. **Cloud Integration:** Uses AWS-related services for the cloud-based AI workflow.

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core backend development |
| FastAPI | REST API development |
| Faster-Whisper | Speech-to-text transcription |
| Boto3 | AWS integration |
| AWS | Cloud infrastructure and AI workflow |
| React | Frontend development (planned) |

---

## 📂 Project Structure

```text
andaaz-se/
│
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   │
│   │   ├── routes/
│   │   │   ├── upload.py
│   │   │   └── transcribe.py
│   │   │
│   │   ├── models/
│   │   │   └── recipe.py
│   │   │
│   │   └── services/
│   │       └── recipe_extraction.py
│   │
│   ├── requirements.txt
│   └── .gitignore
│
└── README.md
```

---

## 🚀 Getting Started

Follow these steps to run the backend locally.

### 1. Clone the Repository

```bash
git clone https://github.com/jyoti9103/andaaz-se.git
```

```bash
cd andaaz-se
```

### 2. Navigate to Backend

```bash
cd backend
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Start the Backend Server

```bash
uvicorn app.main:app --reload --port 8000
```

### 7. Explore API Documentation

Open your browser:

```text
http://127.0.0.1:8000/docs
```

---

## 🔌 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome endpoint |
| GET | `/health` | Backend health check |
| POST | `/api/upload` | Upload cooking audio |
| POST | `/api/transcribe/{filename}` | Transcribe uploaded audio |

---

## 💡 Our Vision

We believe technology should not replace traditions. It should help preserve them.

Millions of Indian recipes exist only in memories, conversations, and kitchens.

With Andaaz Se, we want to:

- Digitize traditional family recipes.
- Preserve regional cooking knowledge.
- Make recipes accessible to future generations.
- Build a smarter and more culturally aware cooking assistant.

**From Grandma's Kitchen to the Digital World.**

---

## 👩‍💻 Team

Built with passion by a team of two developers.

We are exploring the intersection of Artificial Intelligence, Cloud Computing, and everyday Indian experiences.

---

## ❤️ A Little Reminder

Not every recipe needs exact measurements.

Sometimes, all you need is:

**Ek chutki pyaar, thoda sa namak, aur apna andaaz.**

<div align="center">

### 🍲 Andaaz Se — Cook Your Way. Preserve Your Legacy.

**Made with ❤️ for every Indian kitchen.**

</div>
