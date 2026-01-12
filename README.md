# 🤖 My Study Buddy - AI Study Engine

<p align="center">
  <img src="assets/logo.png" alt="My Study Buddy Logo" width="200"/>
</p>

<p align="center">
  <strong>An AI-powered study content generation engine for educational platforms</strong>
</p>

<p align="center">
  <a href="#features">Features</a> •
  <a href="#demo">Live Demo</a> •
  <a href="#installation">Installation</a> •
  <a href="#usage">Usage</a> •
  <a href="#architecture">Architecture</a> •
  <a href="#api">API Reference</a>
</p>

---

## 🎯 Overview

**My Study Buddy** is a standalone AI engine designed to generate structured educational content from study materials. The system transforms text, notes, and documents into interactive learning materials including flashcards, quizzes, matching games, and comprehensive study guides.

### Key Highlights

- ✅ **Modular Design** - Easy to extend and customize
- ✅ **Provider Agnostic** - Supports multiple AI providers (Groq, OpenAI, Google Gemini, HuggingFace)
- ✅ **Structured Outputs** - Consistent JSON format for easy integration
- ✅ **Framework Independent** - No backend framework dependencies
- ✅ **Environment Configuration** - All settings via environment variables

---

## 🚀 Live Demo

**[🔗 Try the Live Demo](https://your-deployment-url.streamlit.app)**

---

## ✨ Features

### 1. 🎴 Flashcard Generation
Generate question-answer pairs from study material for effective memorization.

**Input:**
```text
The cell is the basic unit of life. All living organisms are made up of cells. 
Cells contain genetic material (DNA) and can reproduce. There are two main types: 
prokaryotic cells (no nucleus) and eukaryotic cells (with nucleus).
```

**Output:**
```json
{
  "title": "Cell Biology Basics",
  "flashcards": [
    {
      "id": 1,
      "question": "What is the basic unit of life?",
      "answer": "The cell is the basic unit of life."
    },
    {
      "id": 2,
      "question": "What are the two main types of cells?",
      "answer": "Prokaryotic cells (without nucleus) and eukaryotic cells (with nucleus)."
    }
  ],
  "total_count": 2
}
```

### 2. ❓ Quiz Generation
Create multiple-choice questions with explanations.

**Output:**
```json
{
  "title": "Cell Biology Quiz",
  "questions": [
    {
      "id": 1,
      "question": "Which type of cell contains a nucleus?",
      "options": [
        {"label": "A", "text": "Prokaryotic cell", "is_correct": false},
        {"label": "B", "text": "Eukaryotic cell", "is_correct": true},
        {"label": "C", "text": "Bacterial cell", "is_correct": false},
        {"label": "D", "text": "Viral cell", "is_correct": false}
      ],
      "explanation": "Eukaryotic cells have a membrane-bound nucleus containing DNA."
    }
  ],
  "total_questions": 1
}
```

### 3. 🔗 Matching Sprint
Generate term-definition pairs for vocabulary games.

**Output:**
```json
{
  "title": "Cell Vocabulary",
  "pairs": [
    {
      "id": 1,
      "term": "Nucleus",
      "definition": "Membrane-bound organelle containing genetic material"
    },
    {
      "id": 2,
      "term": "Prokaryotic",
      "definition": "Cell type lacking a membrane-bound nucleus"
    }
  ],
  "total_pairs": 2
}
```

### 4. 📖 Study Guide Builder
Transform notes into organized study guides with outlines, summaries, and key facts.

**Output:**
```json
{
  "title": "Study Guide: Cell Biology",
  "outlines": [
    {
      "id": 1,
      "title": "Introduction to Cells",
      "sub_items": ["Definition", "Characteristics", "Types"]
    }
  ],
  "summary": "Cells are the fundamental building blocks of all living organisms...",
  "bullet_takeaways": [
    "All living things are made of cells",
    "Cells contain DNA and can reproduce"
  ],
  "key_topics": [
    {"id": 1, "topic": "Cell Structure", "importance": "high"}
  ],
  "facts": [
    {"id": 1, "fact": "The cell was discovered by Robert Hooke in 1665", "category": "History"}
  ]
}
```

### 5. ✅ Answer Evaluation (Optional)
Evaluate user answers with scoring and feedback.

**Output:**
```json
{
  "question": "What is a cell?",
  "user_answer": "The basic unit of life",
  "correct_answer": "The cell is the basic structural and functional unit of all living organisms",
  "is_correct": true,
  "score": 0.85,
  "feedback": "Good answer! You correctly identified that cells are the basic unit of life.",
  "suggestions": ["Consider mentioning both structural and functional aspects"]
}
```

---

## 📦 Installation

### Prerequisites
- Python 3.9+
- pip package manager

### Steps

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/ai-study-engine.git
cd ai-study-engine
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# or
venv\Scripts\activate     # Windows
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Configure environment**
```bash
cp .env.example .env
# Edit .env and add your API key
```

5. **Run the application**
```bash
streamlit run app.py
```

---

## ⚙️ Configuration

### Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `GROQ_API_KEY` | Groq API key (recommended) | One of these |
| `OPENAI_API_KEY` | OpenAI API key | One of these |
| `GOOGLE_API_KEY` | Google Gemini API key | One of these |
| `HUGGINGFACE_API_KEY` | HuggingFace API key | One of these |
| `AI_PROVIDER` | Force specific provider | Optional |
| `GROQ_MODEL` | Groq model name | Optional |
| `OPENAI_MODEL` | OpenAI model name | Optional |
| `GOOGLE_MODEL` | Gemini model name | Optional |

### Getting API Keys

| Provider | Free Tier | Get Key |
|----------|-----------|---------|
| **Groq** | ✅ Yes | [console.groq.com](https://console.groq.com/) |
| **OpenAI** | ❌ No | [platform.openai.com](https://platform.openai.com/) |
| **Google Gemini** | ✅ Yes | [makersuite.google.com](https://makersuite.google.com/app/apikey) |
| **HuggingFace** | ✅ Yes | [huggingface.co/settings/tokens](https://huggingface.co/settings/tokens) |

---

## 🏗️ Architecture

```
ai-study-engine/
├── ai_engine/                 # Core AI module
│   ├── __init__.py
│   ├── providers/             # AI provider implementations
│   │   ├── __init__.py
│   │   ├── base.py           # Abstract base provider
│   │   ├── groq_provider.py
│   │   ├── openai_provider.py
│   │   ├── gemini_provider.py
│   │   └── huggingface_provider.py
│   ├── prompts/               # Prompt templates
│   │   ├── __init__.py
│   │   └── templates.py
│   └── services/              # Business logic services
│       ├── __init__.py
│       └── study_services.py
├── models/                    # Data models
│   ├── __init__.py
│   └── schemas.py            # Pydantic schemas
├── utils/                     # Utility functions
│   ├── __init__.py
│   └── helpers.py
├── app.py                     # Streamlit application
├── requirements.txt
├── .env.example
└── README.md
```

### Design Principles

1. **Separation of Concerns**
   - `providers/` - AI model interaction layer
   - `prompts/` - Prompt engineering layer
   - `services/` - Business logic layer
   - `models/` - Data structure definitions

2. **Provider Abstraction**
   - All providers implement `BaseAIProvider` interface
   - Easy to add new providers
   - Runtime provider switching via environment variables

3. **Structured Outputs**
   - All outputs use Pydantic models
   - Consistent JSON schema
   - Validation and serialization built-in

---

## 📚 API Reference

### FlashcardService

```python
from ai_engine.services import FlashcardService
from models.schemas import DifficultyLevel

service = FlashcardService()
result = service.generate(
    content="Your study material here...",
    num_flashcards=10,
    difficulty=DifficultyLevel.MEDIUM,
    additional_instructions="Focus on definitions"
)

print(result.model_dump_json())
```

### QuizService

```python
from ai_engine.services import QuizService

service = QuizService()
result = service.generate(
    content="Your study material here...",
    num_questions=5,
    difficulty=DifficultyLevel.HARD
)
```

### MatchingService

```python
from ai_engine.services import MatchingService

service = MatchingService()
result = service.generate(
    content="Your vocabulary list...",
    num_pairs=10
)
```

### StudyGuideService

```python
from ai_engine.services import StudyGuideService

service = StudyGuideService()
result = service.generate(
    content="Your lecture notes...",
    subject="Biology"
)
```

### EvaluationService

```python
from ai_engine.services import EvaluationService

service = EvaluationService()
result = service.evaluate(
    question="What is photosynthesis?",
    correct_answer="The process by which plants convert sunlight to energy",
    user_answer="Plants making food from sunlight"
)
```

### Custom Provider

```python
from ai_engine.providers import get_provider

# Auto-detect provider
provider = get_provider()

# Or specify provider
provider = get_provider("groq")

# Use with services
service = FlashcardService(provider=provider)
```

---

## 🚀 Deployment

### Streamlit Cloud

1. Push to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect your repository
4. Add secrets in Streamlit Cloud settings:
   ```
   GROQ_API_KEY = "your_key_here"
   ```

### Render

1. Create new Web Service
2. Connect GitHub repository
3. Set build command: `pip install -r requirements.txt`
4. Set start command: `streamlit run app.py --server.port $PORT`
5. Add environment variables in Render dashboard

### Docker

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["streamlit", "run", "app.py", "--server.port=8501"]
```

---

## 🧪 Testing

```bash
# Run tests
python -m pytest tests/

# Test specific service
python -c "
from ai_engine.services import FlashcardService
service = FlashcardService()
result = service.generate('Test content about biology...', num_flashcards=3)
print(result.model_dump_json(indent=2))
"
```

---

## 📄 License

MIT License - see [LICENSE](LICENSE) file for details.

---

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

---

## 📞 Support

- 📧 Email: support@example.com
- 🐛 Issues: [GitHub Issues](https://github.com/yourusername/ai-study-engine/issues)

---

<p align="center">
  Made with ❤️ for learners everywhere
</p>
