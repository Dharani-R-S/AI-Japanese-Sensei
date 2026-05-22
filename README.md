# 🇯🇵 AI Japanese Sensei Ultra

An Anime-Inspired AI-Powered Japanese Learning Assistant built using:

- Gemini AI
- LangChain
- ChromaDB
- HuggingFace Embeddings
- Gradio UI
- Retrieval-Augmented Generation (RAG)

---

# ✨ Features

✅ AI Japanese Tutor  
✅ Upload PDFs / TXT / MD Notes  
✅ Kanji Explanations  
✅ JLPT Learning Assistance  
✅ Vocabulary Learning  
✅ Anime Japanese Understanding  
✅ Semantic Search with RAG  
✅ Quiz Generation  
✅ Memory-Based Conversations  
✅ Modern Premium UI  

---

# 🧠 Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend |
| Gradio | Frontend UI |
| LangChain | AI Orchestration |
| Gemini API | Large Language Model |
| ChromaDB | Vector Database |
| HuggingFace | Embeddings |
| Sentence Transformers | Semantic Search |
| RAG | Intelligent Retrieval |

---

# 📂 Project Structure

```bash
AI_Japanese_Sensei_Ultra/
│
├── Day3.py
├── japanese_sensei_db/
├── README.md
```

---

# ⚙️ Installation

## 1. Clone Project

```bash
git clone https://github.com/yourusername/AI_Japanese_Sensei_Ultra.git
```

---

## 2. Install Dependencies

```bash
pip install gradio
pip install langchain
pip install langchain-community
pip install langchain-google-genai
pip install langchain-huggingface
pip install langchain-chroma
pip install sentence-transformers
pip install chromadb
pip install pypdf
pip install "unstructured[pdf]"
pip install torch
pip install transformers
pip install google-generativeai
pip install grpcio
```

OR

```bash
pip install -r requirements.txt
```

---

# 🔑 Gemini API Key Setup

Get your API Key from:

https://aistudio.google.com/app/apikey

---

## Add API Key

Inside `Day3.py`

```python
GOOGLE_API_KEY = "YOUR_API_KEY"
```

---

# ▶️ Run The Project

```bash
python Day3.py
```

You will see:

```bash
Running on local URL:
http://127.0.0.1:7860
```

Open it in your browser.

---

# 📚 Supported File Types

- PDF
- TXT
- Markdown (.md)

---

# 💬 Example Prompts

```text
Explain て-form
```

```text
Teach me 食 kanji
```

```text
Generate N5 quiz
```

```text
Explain:
大丈夫だよ
```

---

# 🈶 Kanji Learning Features

The AI can explain:

- Meaning
- Onyomi
- Kunyomi
- Example words
- Usage

Example:

```text
食
Meaning: eat/food
Onyomi: ショク
Kunyomi: たべる
```

---

# 🎯 Quiz System

The system can generate:

- JLPT quizzes
- Vocabulary tests
- Grammar practice
- Kanji questions

---

# 🧠 How RAG Works

```text
User Uploads File
        ↓
Document Loader
        ↓
Text Splitter
        ↓
Embeddings
        ↓
ChromaDB Vector Store
        ↓
Retriever
        ↓
Gemini AI
        ↓
Smart AI Response
```

---

# 🌟 Advantages

- Interactive Learning
- Personalized Knowledge Base
- AI-Powered Explanations
- Anime-Based Japanese Learning
- Semantic Search
- Modern UI
- Fast Responses

---

# 🚀 Future Enhancements

- Voice Chat
- Speech Recognition
- OCR Kanji Recognition
- AI Flashcards
- JLPT Adaptive Learning
- Anime Subtitle Analysis
- Mobile App Version

---

# 📸 UI Preview

Modern Anime-Inspired Interface with:
- Glassmorphism UI
- Gradient Themes
- Interactive Chat
- Smart Document Upload

---

# ⚠️ Notes

- Requires internet connection for Gemini API.
- Do not expose your API key publicly.
- Recommended Python Version: 3.10 or 3.11

---

# 👨‍💻 Author

Developed By:
[Your Name]

Department:
Computer Science and Business Systems

---

# 📜 License

This project is for educational and learning purposes.