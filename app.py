"""
My Study Buddy - AI Study Engine
Compatible with Streamlit 1.28.0
Ready for Docker & Render deployment
"""

import streamlit as st
import json
import os
import re

# =============================================================================
# PAGE CONFIG
# =============================================================================
st.set_page_config(
    page_title="My Study Buddy",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =============================================================================
# CUSTOM CSS - FIXED COLORS
# =============================================================================
st.markdown("""
<style>
    /* Main background */
    .stApp { 
        background-color: #FDF6E3; 
    }
    
    .main .block-container { 
        padding-top: 2rem; 
        max-width: 1200px; 
    }
    
    /* Purple buttons */
    .stButton > button {
        background: linear-gradient(135deg, #8B7EC8 0%, #6B5CA5 100%);
        color: white !important;
        border: none;
        border-radius: 12px;
        padding: 0.75rem 2rem;
        font-weight: 600;
        width: 100%;
    }
    
    .stButton > button:hover {
        background: linear-gradient(135deg, #6B5CA5 0%, #5A4B94 100%);
        color: white !important;
    }
    
    /* Feature boxes with visible text */
    .feature-box {
        background: white;
        padding: 1.5rem;
        border-radius: 12px;
        border: 1px solid #E5DDD0;
        margin: 0.5rem 0;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
    }
    
    .feature-box h4 {
        color: #2D2D2D !important;
        font-size: 1.2rem;
        margin-bottom: 0.5rem;
    }
    
    .feature-box p {
        color: #555555 !important;
        font-size: 0.95rem;
        margin: 0;
    }
    
    /* Title styling */
    .main-title {
        color: #6B5CA5 !important;
        font-size: 2.5rem;
        font-weight: 700;
        text-align: center;
        margin: 1rem 0;
    }
    
    .sub-title {
        color: #666666 !important;
        font-size: 1.1rem;
        text-align: center;
        margin-bottom: 2rem;
    }
    
    /* Hide default elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    
    /* Radio buttons in sidebar */
    .stRadio > label {
        color: white !important;
    }
</style>
""", unsafe_allow_html=True)

# =============================================================================
# AI PROVIDER CLASS
# =============================================================================
class AIProvider:
    def __init__(self):
        self.groq_key = os.getenv("GROQ_API_KEY")
        
    def is_configured(self):
        return bool(self.groq_key)
    
    def get_provider_name(self):
        return "Groq (LLaMA 3.3 70B)"
    
    def generate(self, system_prompt: str, user_prompt: str) -> str:
        from groq import Groq
        client = Groq(api_key=self.groq_key)
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.7,
            max_tokens=4096
        )
        return response.choices[0].message.content

# =============================================================================
# HELPER FUNCTIONS
# =============================================================================
def extract_json(text: str) -> dict:
    """Extract JSON from AI response."""
    try:
        return json.loads(text)
    except:
        pass
    
    match = re.search(r'```(?:json)?\s*(.*?)\s*```', text, re.DOTALL)
    if match:
        try:
            return json.loads(match.group(1))
        except:
            pass
    
    match = re.search(r'\{.*\}', text, re.DOTALL)
    if match:
        try:
            return json.loads(match.group(0))
        except:
            pass
    
    raise ValueError(f"Could not extract JSON from response")

# =============================================================================
# PROMPT TEMPLATES
# =============================================================================
FLASHCARD_SYSTEM = """You are an expert educational content creator. Generate high-quality flashcards.
CRITICAL: Respond with ONLY valid JSON. No markdown, no explanation, no code blocks, just pure JSON."""

FLASHCARD_USER = """Create exactly {num} flashcards from this content:

{content}

Return ONLY this JSON (no other text):
{{"title": "Topic Name", "description": "Brief description", "flashcards": [{{"id": 1, "question": "Question 1?", "answer": "Answer 1"}}, {{"id": 2, "question": "Question 2?", "answer": "Answer 2"}}], "total_count": {num}}}"""

QUIZ_SYSTEM = """You are an expert quiz creator. Generate multiple-choice questions.
CRITICAL: Respond with ONLY valid JSON. No markdown, no explanation, no code blocks, just pure JSON."""

QUIZ_USER = """Create exactly {num} multiple-choice questions from this content:

{content}

Return ONLY this JSON (no other text):
{{"title": "Quiz Title", "description": "Brief description", "questions": [{{"id": 1, "question": "Question?", "options": [{{"label": "A", "text": "Option 1", "is_correct": false}}, {{"label": "B", "text": "Option 2", "is_correct": true}}, {{"label": "C", "text": "Option 3", "is_correct": false}}, {{"label": "D", "text": "Option 4", "is_correct": false}}], "explanation": "Explanation why B is correct"}}], "total_questions": {num}}}"""

MATCHING_SYSTEM = """You are an expert at creating educational matching games.
CRITICAL: Respond with ONLY valid JSON. No markdown, no explanation, no code blocks, just pure JSON."""

MATCHING_USER = """Create exactly {num} term-definition pairs from this content:

{content}

Return ONLY this JSON (no other text):
{{"title": "Matching Game Title", "description": "Brief description", "pairs": [{{"id": 1, "term": "Term 1", "definition": "Definition 1"}}, {{"id": 2, "term": "Term 2", "definition": "Definition 2"}}], "total_pairs": {num}}}"""

STUDY_GUIDE_SYSTEM = """You are an expert at creating comprehensive study guides.
CRITICAL: Respond with ONLY valid JSON. No markdown, no explanation, no code blocks, just pure JSON."""

STUDY_GUIDE_USER = """Create a comprehensive study guide from this content:

{content}

Subject: {subject}

Return ONLY this JSON (no other text):
{{"title": "Study Guide: Topic Name", "subject": "{subject}", "outlines": [{{"id": 1, "title": "Section Title", "content": "Section overview", "sub_items": ["Point 1", "Point 2", "Point 3"]}}], "summary": "A comprehensive 2-3 paragraph summary of the material...", "bullet_takeaways": ["Key takeaway 1", "Key takeaway 2", "Key takeaway 3"], "key_topics": [{{"id": 1, "topic": "Important Topic", "importance": "high"}}], "facts": [{{"id": 1, "fact": "Important fact to remember", "category": "Category"}}]}}"""

EVAL_SYSTEM = """You are an expert educational assessor. Evaluate student answers fairly.
CRITICAL: Respond with ONLY valid JSON. No markdown, no explanation, no code blocks, just pure JSON."""

EVAL_USER = """Evaluate this student's answer:

Question: {question}
Correct Answer: {correct}
Student's Answer: {user_answer}

Return ONLY this JSON (no other text):
{{"question": "{question}", "user_answer": "{user_answer}", "correct_answer": "{correct}", "is_correct": true, "score": 0.85, "feedback": "Detailed feedback about the answer quality", "suggestions": ["Suggestion for improvement 1", "Suggestion 2"]}}"""

# =============================================================================
# SIDEBAR
# =============================================================================
with st.sidebar:
    st.markdown("## 📚 Study Buddy")
    st.caption("AI-Powered Learning")
    st.markdown("---")
    
    page = st.radio(
        "Navigate",
        ["🏠 Home", "🎴 Flashcards", "❓ Quiz", "🔗 Matching", "📖 Study Guide", "✅ Evaluation"],
        label_visibility="collapsed"
    )
    
    st.markdown("---")
    st.markdown("### ⚙️ AI Provider")
    provider = AIProvider()
    if provider.is_configured():
        st.success(f"✅ {provider.get_provider_name()}")
    else:
        st.error("❌ Not configured")
        st.caption("Set GROQ_API_KEY")

# =============================================================================
# HOME PAGE
# =============================================================================
if page == "🏠 Home":
    # Robot mascot
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown("""
        <div style="text-align: center;">
            <svg width="100" height="120" viewBox="0 0 120 140" fill="none" xmlns="http://www.w3.org/2000/svg">
                <circle cx="60" cy="12" r="8" fill="#8B7EC8"/>
                <rect x="57" y="18" width="6" height="15" fill="#8B7EC8"/>
                <rect x="20" y="30" width="80" height="60" rx="12" fill="#B8ACE0"/>
                <rect x="25" y="35" width="70" height="50" rx="8" fill="#E8E4F0"/>
                <circle cx="45" cy="55" r="10" fill="white"/>
                <circle cx="75" cy="55" r="10" fill="white"/>
                <circle cx="45" cy="55" r="5" fill="#2D2D2D"/>
                <circle cx="75" cy="55" r="5" fill="#2D2D2D"/>
                <rect x="40" y="72" width="40" height="6" rx="3" fill="#2D2D2D"/>
                <rect x="30" y="95" width="60" height="40" rx="8" fill="#8B7EC8"/>
                <rect x="10" y="100" width="18" height="8" rx="4" fill="#B8ACE0"/>
                <rect x="92" y="100" width="18" height="8" rx="4" fill="#B8ACE0"/>
            </svg>
        </div>
        """, unsafe_allow_html=True)
    
    # Title
    st.markdown('<h1 class="main-title">My Study Buddy</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-title">Turn your notes into flashcards, quizzes, study guides, and fun study games.</p>', unsafe_allow_html=True)
    
    # Feature cards
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="feature-box">
            <h4>🎴 Flashcards</h4>
            <p>Generate question-answer pairs for effective memorization.</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="feature-box">
            <h4>🔗 Matching Sprint</h4>
            <p>Create term-definition matching games.</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="feature-box">
            <h4>❓ Quiz Race</h4>
            <p>Create multiple-choice quizzes to test knowledge.</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="feature-box">
            <h4>📖 Study Guide</h4>
            <p>Transform notes into organized summaries.</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("")
    st.info("👈 Select a feature from the sidebar to get started!")

# =============================================================================
# FLASHCARD PAGE
# =============================================================================
elif page == "🎴 Flashcards":
    st.markdown("## 🎴 Flashcard Generation")
    st.write("Generate question-answer pairs from your study material")
    
    if not provider.is_configured():
        st.error("❌ AI Provider not configured. Set GROQ_API_KEY environment variable.")
    else:
        st.markdown("### 📝 Your Content")
        content = st.text_area("Paste your study material:", height=200, 
                              placeholder="Paste notes, textbook content, or any study material here...",
                              key="fc_content")
        
        st.markdown("### ⚙️ Settings")
        col1, col2 = st.columns(2)
        with col1:
            num = st.selectbox("Number of Flashcards", [5, 10, 15, 20], index=1, key="fc_num")
        with col2:
            label = st.text_input("Label (optional)", placeholder="e.g., Biology Ch5", key="fc_label")
        
        if st.button("🚀 Generate Flashcards", use_container_width=True, key="fc_btn"):
            if not content or len(content.strip()) < 50:
                st.error("Please provide more content (at least 50 characters).")
            else:
                with st.spinner("🔄 Generating flashcards..."):
                    try:
                        prompt = FLASHCARD_USER.format(num=num, content=content)
                        response = provider.generate(FLASHCARD_SYSTEM, prompt)
                        result = extract_json(response)
                        
                        st.markdown("---")
                        st.markdown(f"### 🎴 {result.get('title', 'Flashcards')}")
                        st.success(f"✅ Generated {result.get('total_count', len(result.get('flashcards', [])))} flashcards!")
                        
                        for card in result.get('flashcards', []):
                            with st.expander(f"Card {card['id']}: {card['question'][:50]}..."):
                                st.markdown(f"**❓ Question:** {card['question']}")
                                st.markdown(f"**💡 Answer:** {card['answer']}")
                        
                        st.download_button("📥 Download JSON", json.dumps(result, indent=2), "flashcards.json", key="fc_dl")
                    except Exception as e:
                        st.error(f"❌ Error: {e}")

# =============================================================================
# QUIZ PAGE
# =============================================================================
elif page == "❓ Quiz":
    st.markdown("## ❓ Quiz Race")
    st.write("Generate multiple-choice questions from your study material")
    
    if not provider.is_configured():
        st.error("❌ AI Provider not configured. Set GROQ_API_KEY environment variable.")
    else:
        content = st.text_area("Paste your study material:", height=200, key="qz_content")
        
        col1, col2 = st.columns(2)
        with col1:
            num = st.selectbox("Number of Questions", [5, 10, 15, 20], index=1, key="qz_num")
        with col2:
            label = st.text_input("Label", key="qz_label")
        
        if st.button("🚀 Generate Quiz", use_container_width=True, key="qz_btn"):
            if not content or len(content.strip()) < 50:
                st.error("Please provide more content.")
            else:
                with st.spinner("🔄 Creating quiz..."):
                    try:
                        prompt = QUIZ_USER.format(num=num, content=content)
                        response = provider.generate(QUIZ_SYSTEM, prompt)
                        result = extract_json(response)
                        
                        st.markdown("---")
                        st.success(f"✅ Generated {result.get('total_questions', 0)} questions!")
                        
                        for q in result.get('questions', []):
                            with st.expander(f"Q{q['id']}: {q['question'][:50]}..."):
                                st.markdown(f"**{q['question']}**")
                                for opt in q.get('options', []):
                                    icon = "✅" if opt.get('is_correct') else "⚪"
                                    st.markdown(f"{icon} **{opt['label']}.** {opt['text']}")
                                if q.get('explanation'):
                                    st.info(f"💡 {q['explanation']}")
                        
                        st.download_button("📥 Download", json.dumps(result, indent=2), "quiz.json", key="qz_dl")
                    except Exception as e:
                        st.error(f"❌ Error: {e}")

# =============================================================================
# MATCHING PAGE
# =============================================================================
elif page == "🔗 Matching":
    st.markdown("## 🔗 Matching Sprint")
    st.write("Create term-definition matching games")
    
    if not provider.is_configured():
        st.error("❌ AI Provider not configured. Set GROQ_API_KEY environment variable.")
    else:
        content = st.text_area("Paste your content:", height=200, key="mt_content")
        num = st.selectbox("Number of Pairs", [5, 10, 15, 20], index=1, key="mt_num")
        
        if st.button("🚀 Generate Matching Game", use_container_width=True, key="mt_btn"):
            if not content or len(content.strip()) < 50:
                st.error("Please provide more content.")
            else:
                with st.spinner("🔄 Creating matching pairs..."):
                    try:
                        prompt = MATCHING_USER.format(num=num, content=content)
                        response = provider.generate(MATCHING_SYSTEM, prompt)
                        result = extract_json(response)
                        
                        st.markdown("---")
                        st.success(f"✅ Generated {result.get('total_pairs', 0)} pairs!")
                        
                        col1, col2 = st.columns(2)
                        with col1:
                            st.markdown("#### 📌 Terms")
                            for p in result.get('pairs', []):
                                st.info(f"**{p['term']}**")
                        
                        with col2:
                            st.markdown("#### 📝 Definitions")
                            import random
                            pairs = result.get('pairs', [])[:]
                            random.shuffle(pairs)
                            for p in pairs:
                                st.warning(p['definition'])
                        
                        with st.expander("🔑 Answer Key"):
                            for p in result.get('pairs', []):
                                st.markdown(f"**{p['term']}** → {p['definition']}")
                        
                        st.download_button("📥 Download", json.dumps(result, indent=2), "matching.json", key="mt_dl")
                    except Exception as e:
                        st.error(f"❌ Error: {e}")

# =============================================================================
# STUDY GUIDE PAGE
# =============================================================================
elif page == "📖 Study Guide":
    st.markdown("## 📖 Study Guide Builder")
    st.write("Transform notes into comprehensive study guides")
    
    if not provider.is_configured():
        st.error("❌ AI Provider not configured. Set GROQ_API_KEY environment variable.")
    else:
        content = st.text_area("Paste your content:", height=250, key="sg_content")
        
        col1, col2 = st.columns(2)
        with col1:
            title = st.text_input("Title", key="sg_title")
        with col2:
            subject = st.text_input("Subject", value="General", key="sg_subject")
        
        if st.button("🚀 Generate Study Guide", use_container_width=True, key="sg_btn"):
            if not content or len(content.strip()) < 100:
                st.error("Please provide more content (at least 100 characters).")
            else:
                with st.spinner("🔄 Building study guide..."):
                    try:
                        prompt = STUDY_GUIDE_USER.format(content=content, subject=subject)
                        response = provider.generate(STUDY_GUIDE_SYSTEM, prompt)
                        result = extract_json(response)
                        
                        st.markdown("---")
                        st.markdown(f"## 📚 {result.get('title', 'Study Guide')}")
                        st.success("✅ Study guide generated!")
                        
                        tab1, tab2, tab3, tab4 = st.tabs(["📋 Outline", "📝 Summary", "🔑 Topics", "📌 Facts"])
                        
                        with tab1:
                            for o in result.get('outlines', []):
                                st.markdown(f"**{o.get('id', '')}. {o.get('title', '')}**")
                                if o.get('content'):
                                    st.markdown(f"   {o['content']}")
                                for s in o.get('sub_items', []):
                                    st.markdown(f"   • {s}")
                        
                        with tab2:
                            st.markdown(result.get('summary', ''))
                            st.markdown("#### 💡 Key Takeaways")
                            for t in result.get('bullet_takeaways', []):
                                st.markdown(f"• {t}")
                        
                        with tab3:
                            for t in result.get('key_topics', []):
                                icon = {"high": "🔴", "medium": "🟡", "low": "🟢"}.get(t.get('importance', ''), "⚪")
                                st.markdown(f"{icon} **{t.get('topic', '')}**")
                        
                        with tab4:
                            for f in result.get('facts', []):
                                cat = f"[{f.get('category', '')}]" if f.get('category') else ""
                                st.markdown(f"• {f.get('fact', '')} {cat}")
                        
                        st.download_button("📥 Download", json.dumps(result, indent=2), "study_guide.json", key="sg_dl")
                    except Exception as e:
                        st.error(f"❌ Error: {e}")

# =============================================================================
# EVALUATION PAGE
# =============================================================================
elif page == "✅ Evaluation":
    st.markdown("## ✅ Answer Evaluation")
    st.write("Get AI feedback on your answers")
    
    if not provider.is_configured():
        st.error("❌ AI Provider not configured. Set GROQ_API_KEY environment variable.")
    else:
        question = st.text_area("Question:", height=80, key="ev_q")
        
        col1, col2 = st.columns(2)
        with col1:
            correct = st.text_area("Correct Answer:", height=120, key="ev_correct")
        with col2:
            user_ans = st.text_area("Your Answer:", height=120, key="ev_user")
        
        if st.button("🔍 Evaluate Answer", use_container_width=True, key="ev_btn"):
            if not all([question, correct, user_ans]):
                st.error("Please fill in all fields.")
            else:
                with st.spinner("🔄 Evaluating..."):
                    try:
                        prompt = EVAL_USER.format(question=question, correct=correct, user_answer=user_ans)
                        response = provider.generate(EVAL_SYSTEM, prompt)
                        result = extract_json(response)
                        
                        st.markdown("---")
                        
                        score = result.get('score', 0)
                        score_pct = int(float(score) * 100)
                        
                        col1, col2, col3 = st.columns(3)
                        with col1:
                            st.metric("Score", f"{score_pct}%")
                        with col2:
                            status = "✅ Correct" if result.get('is_correct') else "❌ Needs Work"
                            st.metric("Status", status)
                        with col3:
                            grade = "A" if score_pct >= 90 else "B" if score_pct >= 80 else "C" if score_pct >= 70 else "D" if score_pct >= 60 else "F"
                            st.metric("Grade", grade)
                        
                        st.info(f"**Feedback:** {result.get('feedback', '')}")
                        
                        if result.get('suggestions'):
                            st.markdown("**💡 Suggestions:**")
                            for s in result.get('suggestions', []):
                                st.markdown(f"• {s}")
                    except Exception as e:
                        st.error(f"❌ Error: {e}")
