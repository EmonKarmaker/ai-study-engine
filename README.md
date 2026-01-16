# 🤖 AI Study Engine

An AI-powered study platform that transforms your notes into interactive learning tools.

🔗 **Live Demo:** https://ai-study-engine.onrender.com  
📁 **GitHub:** https://github.com/EmonKarmaker/ai-study-engine

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| 🎴 **Flashcards** | Generate Q&A pairs from study content |
| ❓ **Quiz** | Create MCQ quizzes (AI + Manual) |
| 📝 **Summary** | Condense long notes into key points |
| ✅ **Evaluation** | Get AI feedback on your answers |
| 🔗 **Matching** | Term-definition matching games |
| 📖 **Study Guide** | Comprehensive study materials |

---

## 🛠 Tech Stack

- **Python 3.11.9** - Programming language
- **Streamlit** - Web UI framework
- **Groq API** - AI provider
- **LLaMA 3.3 70B** - Language model
- **SQLite** - Database
- **Docker** - Containerization
- **Render** - Deployment

---

## 📁 Project Structure

```
ai-study-engine/
│
├── app.py                      # Main application (entry point)
├── requirements.txt            # Python dependencies
├── Dockerfile                  # Docker configuration
├── render.yaml                 # Render deployment config
├── .env.example                # Environment template
├── .gitignore                  # Git ignore rules
├── .dockerignore               # Docker ignore rules
├── README.md                   # Documentation
│
├── ai_engine/                  # AI Module
│   ├── __init__.py             # Package exports
│   ├── provider.py             # Groq API client class
│   ├── prompts.py              # All prompt templates
│   └── generator.py            # Content generation functions
│
├── models/                     # Data Models
│   ├── __init__.py             # Package exports
│   ├── flashcard.py            # Flashcard data structure
│   ├── quiz.py                 # Quiz question structure
│   ├── evaluation.py           # Evaluation structure
│   └── study_guide.py          # Study guide structure
│
├── utils/                      # Utilities
│   ├── __init__.py             # Package exports
│   ├── json_parser.py          # JSON extraction from AI
│   └── helpers.py              # General helper functions
│
├── examples/                   # Example JSON outputs
│   ├── flashcard_example.json
│   ├── quiz_example.json
│   ├── evaluation_example.json
│   └── study_guide_example.json
│
└── assets/                     # Static assets (images)
    └── study.png
```

---

## 📖 Code Explanation

### ai_engine/provider.py

The AI Provider class handles all communication with Groq API.

```python
class AIProvider:
    def __init__(self):
        # Load API key from environment
        self.api_key = os.getenv("GROQ_API_KEY")
        self.model = "llama-3.3-70b-versatile"
        self.temperature = 0.5  # 0=focused, 1=creative
        self.max_tokens = 4096
    
    def generate(self, system_prompt, user_prompt):
        # Call Groq API with prompts
        # Returns generated text
```

**Key concepts:**
- `system_prompt`: Defines AI's role and rules
- `user_prompt`: The actual task with content
- `temperature`: Controls randomness (0.5 = balanced)
- `max_tokens`: Limits response length

---

### ai_engine/prompts.py

Contains all prompt templates for each feature.

```python
FLASHCARD_SYSTEM = """You are an expert flashcard creator.
RULES:
1. Questions MUST come from provided content
2. Output ONLY valid JSON
..."""

FLASHCARD_USER = """Create {num} flashcards from:
{content}
Output JSON: {"flashcards": [...]}"""
```

**Why two prompts?**
- `SYSTEM`: Sets AI behavior (consistent across calls)
- `USER`: Contains specific task with placeholders

---

### utils/json_parser.py

Extracts JSON from AI responses using multiple fallback methods.

```python
def extract_json(text):
    # Method 1: Direct parse
    try:
        return json.loads(text)
    except:
        pass
    
    # Method 2: Find ```json``` blocks
    match = re.search(r'```json\s*(.*?)\s*```', text)
    ...
    
    # Method 3: Find {...} with regex
    ...
```

**Why multiple methods?**
AI doesn't always return clean JSON. It might add markdown or explanations.

---

### models/quiz.py

Defines data structures for quiz questions.

```python
@dataclass
class QuizOption:
    label: str      # A, B, C, D
    text: str       # Option text
    is_correct: bool

@dataclass
class QuizQuestion:
    id: int
    question: str
    options: List[QuizOption]
```

---

## 🚀 Installation

### 1. Clone Repository

```bash
git clone https://github.com/EmonKarmaker/ai-study-engine.git
cd ai-study-engine
```

### 2. Create Virtual Environment

```bash
# Windows
py -3.11 -m venv venv
venv\Scripts\activate

# macOS/Linux
python3.11 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment

```bash
cp .env.example .env
# Edit .env and add your GROQ_API_KEY
```

### 5. Run Application

```bash
streamlit run app.py
```

Open http://localhost:8501

---

## ⚙️ Configuration

### Get Groq API Key

1. Go to https://console.groq.com
2. Sign up / Log in
3. Create API Key
4. Copy to `.env` file

### Environment Variables

```env
GROQ_API_KEY=gsk_xxxxxxxxxxxxx
```

---

## 🚢 Deployment

### Deploy to Render

1. Push code to GitHub
2. Go to Render.com → New → Web Service
3. Connect repository
4. Settings:
   - Environment: Docker
   - Plan: Free
5. Add environment variable: `GROQ_API_KEY`
6. Deploy

### Deploy with Docker

```bash
# Build
docker build -t ai-study-engine .

# Run
docker run -p 8501:8501 -e GROQ_API_KEY=xxx ai-study-engine
```

---

## 📋 API Reference

### AIProvider

```python
from ai_engine import AIProvider

provider = AIProvider()

if provider.is_configured():
    response = provider.generate(
        system_prompt="You are helpful",
        user_prompt="Hello!"
    )
```

### Generate Flashcards

```python
from ai_engine import generate_flashcards

response = generate_flashcards(
    content="Photosynthesis is...",
    num=5
)
```

### Extract JSON

```python
from utils import extract_json

data = extract_json('```json {"name": "test"} ```')
# Returns: {"name": "test"}
```

---

## 🔧 Troubleshooting

| Problem | Solution |
|---------|----------|
| API key not working | Check `.env` format, no quotes |
| Module not found | Run `pip install -r requirements.txt` |
| PDF extraction fails | Check if PDF has text (not scanned) |

---

## 📝 License

MIT License

---

## 👤 Author

**Emon Karmaker**  
GitHub: [@EmonKarmaker](https://github.com/EmonKarmaker)
