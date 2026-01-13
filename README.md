# 🤖 AI Study Engine

[![Live Demo](https://img.shields.io/badge/Live%20Demo-ai--study--engine.onrender.com-brightgreen)](https://ai-study-engine.onrender.com/)
[![Python](https://img.shields.io/badge/Python-3.11.9-blue.svg)](https://www.python.org/downloads/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28.0+-red.svg)](https://streamlit.io/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

An AI-powered study management platform that transforms study materials into interactive learning tools. Built as part of a technical assessment for AI Developer position.

---

## 📋 Table of Contents

- [Features](#-features)
- [Live Demo](#-live-demo)
- [System Requirements](#-system-requirements)
- [Installation](#-installation)
- [Configuration](#-configuration)
- [Usage](#-usage)
- [Project Structure](#-project-structure)
- [API Documentation](#-api-documentation)
- [Input/Output Examples](#-inputoutput-examples)
- [Deployment](#-deployment)
- [Technical Details](#-technical-details)

---

## ✨ Features

### Core AI Features

| Feature | Description | Status |
|---------|-------------|--------|
| 🎴 **Flashcard Generation** | Generate question-answer pairs from study content for effective memorization | ✅ |
| ❓ **Quiz Generation** | Create multiple-choice questions with explanations from any content | ✅ |
| 📝 **Notes Summarization** | Produce concise summaries from long study notes while preserving key concepts | ✅ |
| ✅ **Answer Evaluation** | AI-powered feedback on student answers with scoring and suggestions | ✅ |
| 🔗 **Matching Sprint** | Create term-definition matching games for interactive learning | ✅ |
| 📖 **Study Guide** | Transform notes into comprehensive, organized study guides | ✅ |

### Additional Features

- 🔐 **User Authentication** - Sign up / Login system with secure password hashing
- 📤 **File Upload Support** - Upload PDF and TXT files for content extraction
- ✏️ **Manual Quiz Creation** - Create custom quiz questions manually
- 🎮 **Interactive Quiz Mode** - Take quizzes with instant scoring and feedback
- 📊 **Performance Metrics** - Track scores, grades, and improvement suggestions
- 🎨 **Modern UI** - Clean, responsive design following Figma specifications

---

## 🌐 Live Demo

**Try the app now:** [https://ai-study-engine.onrender.com/](https://ai-study-engine.onrender.com/)

---

## 💻 System Requirements

- **Python:** 3.11.9 (recommended)
- **Operating System:** Windows, macOS, or Linux
- **RAM:** 2GB minimum
- **Internet:** Required for AI API calls

### Dependencies

```txt
streamlit>=1.28.0
groq>=0.11.0
python-dotenv>=1.0.0
PyPDF2>=3.0.0
```

---

## 🚀 Installation

### Option 1: Using venv (Recommended)

```bash
# Clone the repository
git clone https://github.com/EmonKarmaker/ai-study-engine.git
cd ai-study-engine

# Create virtual environment with Python 3.11.9
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Option 2: Using Conda

```bash
# Create conda environment
conda create -n study-engine python=3.11.9
conda activate study-engine

# Clone and install
git clone https://github.com/EmonKarmaker/ai-study-engine.git
cd ai-study-engine
pip install -r requirements.txt
```

### Option 3: Using pyenv

```bash
# Install Python 3.11.9
pyenv install 3.11.9
pyenv local 3.11.9

# Clone and setup
git clone https://github.com/EmonKarmaker/ai-study-engine.git
cd ai-study-engine
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

---

## ⚙️ Configuration

### 1. Create Environment File

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key_here
```

### 2. Get Groq API Key

1. Visit [https://console.groq.com/](https://console.groq.com/)
2. Sign up or log in
3. Navigate to **API Keys**
4. Click **Create API Key**
5. Copy the key to your `.env` file

### 3. Run the Application

```bash
streamlit run app.py
```

The app will open at `http://localhost:8501`

---

## 📖 Usage

### Getting Started

1. **Launch the app** - Run `streamlit run app.py`
2. **Sign Up / Log In** - Create an account or log in
3. **Select a feature** - Choose from the sidebar menu
4. **Input content** - Paste text or upload a file
5. **Generate** - Click the generate button
6. **Review results** - View and interact with generated content

### Feature Guide

#### 🎴 Flashcard Generation
1. Navigate to **Flashcards** in sidebar
2. Paste your study notes
3. Select number of flashcards (5-20)
4. Click **Generate Flashcards**
5. Review Q&A pairs in expandable cards

#### ❓ Quiz Generation
1. Navigate to **Quiz** in sidebar
2. Choose **AI Generate** or **Create Manual**
3. For AI: Upload content → Configure settings → Generate
4. For Manual: Add questions one by one
5. Take the quiz and view your score

#### 📝 Notes Summarization
1. Navigate to **Notes Summary** in sidebar
2. Paste long notes or upload PDF/TXT
3. Click **Generate Summary**
4. View: Overview, Key Points, Terms, Takeaways

#### ✅ Answer Evaluation
1. Navigate to **Evaluation** in sidebar
2. Enter the question
3. Enter the correct answer
4. Enter your answer
5. Click **Evaluate** to get AI feedback

---

## 📁 Project Structure

```
ai-study-engine/
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
├── .env                   # Environment variables (not in repo)
├── .env.example          # Environment template
├── .gitignore            # Git ignore rules
├── Dockerfile            # Docker configuration
├── README.md             # This file
├── users.db              # SQLite database (auto-created)
├── view_users.py         # Database viewer utility
│
├── ai_engine/            # AI logic modules
│   ├── __init__.py
│   ├── provider.py       # AI provider abstraction
│   ├── prompts.py        # Prompt templates
│   └── generator.py      # Content generators
│
├── models/               # Data models
│   ├── __init__.py
│   ├── flashcard.py      # Flashcard dataclass
│   ├── quiz.py           # Quiz dataclass
│   ├── study_guide.py    # Study guide dataclass
│   └── evaluation.py     # Evaluation dataclass
│
├── utils/                # Utility functions
│   ├── __init__.py
│   └── json_parser.py    # JSON extraction utilities
│
└── examples/             # Input/Output examples
    ├── flashcard_example.json
    ├── quiz_example.json
    ├── study_guide_example.json
    └── evaluation_example.json
```

---

## 📡 API Documentation

### AI Provider Interface

The system uses a modular AI provider architecture that can be extended to support multiple backends.

```python
class AIProvider:
    def is_configured(self) -> bool:
        """Check if provider is properly configured"""
        
    def generate(self, system_prompt: str, user_prompt: str) -> str:
        """Generate AI response"""
        
    def get_provider_name(self) -> str:
        """Return provider display name"""
```

### Current Provider: Groq

- **Model:** `llama-3.3-70b-versatile`
- **Temperature:** 0.5
- **Max Tokens:** 4096

### Switching Providers

To add a new provider:

1. Create a new class implementing the `AIProvider` interface
2. Add configuration check in `is_configured()`
3. Implement `generate()` method
4. Update environment variable handling

---

## 📊 Input/Output Examples

### Flashcard Generation

**Input:**
```json
{
  "content": "Photosynthesis is the process by which plants convert light energy into chemical energy. It occurs in chloroplasts using chlorophyll.",
  "num_flashcards": 3
}
```

**Output:**
```json
{
  "title": "Photosynthesis Basics",
  "flashcards": [
    {
      "id": 1,
      "question": "What is photosynthesis?",
      "answer": "The process by which plants convert light energy into chemical energy"
    },
    {
      "id": 2,
      "question": "Where does photosynthesis occur?",
      "answer": "In the chloroplasts"
    },
    {
      "id": 3,
      "question": "What pigment is used in photosynthesis?",
      "answer": "Chlorophyll"
    }
  ]
}
```

### Quiz Generation

**Input:**
```json
{
  "content": "The cell is the basic unit of life. Prokaryotic cells lack a nucleus, while eukaryotic cells have one.",
  "num_questions": 2
}
```

**Output:**
```json
{
  "title": "Cell Biology Quiz",
  "questions": [
    {
      "id": 1,
      "question": "What is the basic unit of life?",
      "options": [
        {"label": "A", "text": "Atom", "is_correct": false},
        {"label": "B", "text": "Cell", "is_correct": true},
        {"label": "C", "text": "Molecule", "is_correct": false},
        {"label": "D", "text": "Tissue", "is_correct": false}
      ],
      "explanation": "The cell is the basic unit of life as all organisms are composed of cells."
    }
  ]
}
```

### Notes Summarization

**Input:**
```json
{
  "content": "Long study notes about a topic covering multiple paragraphs with detailed information...",
  "type": "summarize"
}
```

**Output:**
```json
{
  "title": "Summary",
  "overview": "Brief 2-3 sentence overview of the main topic",
  "key_points": [
    "Key point 1 from the content",
    "Key point 2 from the content",
    "Key point 3 from the content"
  ],
  "terms": [
    {"term": "Important Term", "definition": "What it means in context"}
  ],
  "takeaways": [
    "Main insight 1",
    "Main insight 2"
  ]
}
```

### Answer Evaluation

**Input:**
```json
{
  "question": "What is photosynthesis?",
  "correct_answer": "Photosynthesis is the process by which plants convert light energy into chemical energy stored in glucose.",
  "user_answer": "Plants use sunlight to make food."
}
```

**Output:**
```json
{
  "is_correct": true,
  "score": 0.75,
  "feedback": "Your answer captures the basic concept but lacks detail about the chemical energy conversion.",
  "suggestions": [
    "Mention that the energy is stored as glucose",
    "Include that it occurs in chloroplasts"
  ]
}
```

---

## 🚢 Deployment

### Deploy to Render

1. Push code to GitHub
2. Go to [render.com](https://render.com)
3. Create new **Web Service**
4. Connect your GitHub repository
5. Configure:
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `streamlit run app.py --server.port $PORT --server.address 0.0.0.0`
6. Add environment variable: `GROQ_API_KEY`
7. Deploy!

### Deploy with Docker

```bash
# Build image
docker build -t ai-study-engine .

# Run container
docker run -p 8501:8501 -e GROQ_API_KEY=your_key ai-study-engine
```

### Dockerfile

```dockerfile
FROM python:3.11.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8501

CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

---

## 🔧 Technical Details

### Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     Streamlit Frontend                       │
├─────────────────────────────────────────────────────────────┤
│  ┌─────────┐  ┌─────────┐  ┌─────────┐  ┌─────────────────┐ │
│  │Flashcard│  │  Quiz   │  │ Summary │  │   Evaluation    │ │
│  │  Page   │  │  Page   │  │  Page   │  │     Page        │ │
│  └────┬────┘  └────┬────┘  └────┬────┘  └────────┬────────┘ │
│       │            │            │                │          │
│       └────────────┴────────────┴────────────────┘          │
│                            │                                 │
│                    ┌───────┴───────┐                        │
│                    │  AI Provider  │                        │
│                    │   (Groq API)  │                        │
│                    └───────┬───────┘                        │
│                            │                                 │
│                    ┌───────┴───────┐                        │
│                    │ JSON Parser   │                        │
│                    └───────────────┘                        │
└─────────────────────────────────────────────────────────────┘
```

### Design Decisions

1. **Modular AI Provider:** Easy to swap AI backends (Groq, OpenAI, Anthropic, etc.)
2. **JSON Output Format:** All AI responses are structured JSON for reliability
3. **Environment Variables:** Secure API key management
4. **SQLite Database:** Lightweight user authentication storage
5. **Session State:** Streamlit session management for quiz flow

### Security Considerations

- Passwords are hashed using SHA-256
- API keys stored in environment variables
- `.env` file excluded from version control
- Input sanitization for AI prompts

---

## 📝 Assignment Requirements Checklist

### Core AI Features ✅
- [x] **Flashcard Generation** - Generate Q&A pairs from content
- [x] **Quiz Generation** - Create MCQ questions with explanations  
- [x] **Notes Summarization** - Produce concise summaries preserving key concepts
- [x] **Answer Evaluation** - AI feedback with scoring and suggestions

### System Requirements ✅
- [x] Modular architecture (separate ai_engine/, models/, utils/)
- [x] Backend-independent design (switchable AI providers)
- [x] JSON output format for all AI responses
- [x] Environment variable configuration (.env support)

### UI Requirements (Figma) ✅
- [x] Cream background (#FDF6E3)
- [x] Purple accents (#6B5CA5)
- [x] Splash screen with robot mascot
- [x] 3-step onboarding flow
- [x] Login/Signup screens (both options shown)
- [x] All feature pages implemented
- [x] Quiz creation flow (upload → settings → play)
- [x] Manual quiz creation (Rational View)

### Deployment ✅
- [x] Dockerfile included
- [x] requirements.txt with all dependencies
- [x] Live deployment on Render
- [x] Comprehensive README documentation

---

## 👤 Author

**Emon Karmaker**
- GitHub: [@EmonKarmaker](https://github.com/EmonKarmaker)

---

## 📄 License

This project is licensed under the MIT License.

---

<p align="center">
  Made with ❤️ for the AI Study Engine Technical Assessment
</p>
