# =========================================================
# 🇯🇵 AI Japanese Sensei Ultra
# FINAL FULLY WORKING VERSION
# Compatible With Older/Newer Gradio Versions
# =========================================================

import os
import random
import gradio as gr

from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader,
    UnstructuredMarkdownLoader
)

from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_huggingface import HuggingFaceEmbeddings

from langchain_chroma import Chroma

from langchain_google_genai import ChatGoogleGenerativeAI

from langchain.chains import ConversationalRetrievalChain

from langchain.memory import ConversationBufferMemory

# =========================================================
# 🔑 GEMINI API KEY
# =========================================================

GOOGLE_API_KEY = "PASTE_YOUR_GEMINI_API_KEY_HERE"

os.environ["GOOGLE_API_KEY"] = GOOGLE_API_KEY

# =========================================================
# 📂 DATABASE
# =========================================================

DB_DIR = "./japanese_sensei_db"

if not os.path.exists(DB_DIR):
    os.makedirs(DB_DIR)

# =========================================================
# 🧠 EMBEDDINGS
# =========================================================

print("🧠 Loading Embeddings...")

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

print("✅ Embeddings Loaded!")

# =========================================================
# 🗄️ VECTOR DATABASE
# =========================================================

vectorstore = Chroma(
    persist_directory=DB_DIR,
    embedding_function=embeddings
)

retriever = vectorstore.as_retriever(
    search_kwargs={"k": 5}
)

print("✅ Vector Database Ready!")

# =========================================================
# 🤖 GEMINI MODEL
# =========================================================

try:

    llm = ChatGoogleGenerativeAI(
        model="gemini-1.5-flash",
        google_api_key=GOOGLE_API_KEY,
        temperature=0.3
    )

    print("✅ Gemini Connected!")

except Exception as e:

    print("❌ Gemini Error:")
    print(e)

    exit()

# =========================================================
# 🧠 MEMORY
# =========================================================

memory = ConversationBufferMemory(
    memory_key="chat_history",
    return_messages=True,
    output_key="answer"
)

# =========================================================
# 📜 SYSTEM PROMPT
# =========================================================

SYSTEM_PROMPT = """
You are AI Japanese Sensei Ultra.

You are:
- Friendly
- Smart
- Motivating
- Anime-inspired Japanese tutor

Help users learn:
- Hiragana
- Katakana
- Kanji
- Vocabulary
- JLPT
- Anime Japanese
- Conversation Japanese

RULES:
1. Explain clearly.
2. Use beginner-friendly English.
3. Add Japanese examples.
4. Include romaji when useful.
5. Encourage learners.
6. Use uploaded documents if available.
"""

# =========================================================
# 🔗 RAG CHAIN
# =========================================================

qa_chain = ConversationalRetrievalChain.from_llm(
    llm=llm,
    retriever=retriever,
    memory=memory,
    return_source_documents=True
)

# =========================================================
# 📄 FILE PROCESSING
# =========================================================

def process_document(file):

    if file is None:
        return "❌ Please Upload A File"

    path = file.name

    ext = os.path.splitext(path)[1].lower()

    try:

        if ext == ".pdf":

            loader = PyPDFLoader(path)

        elif ext == ".txt":

            loader = TextLoader(
                path,
                encoding="utf-8"
            )

        elif ext == ".md":

            loader = UnstructuredMarkdownLoader(path)

        else:

            return "❌ Unsupported File"

        docs = loader.load()

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200
        )

        chunks = splitter.split_documents(docs)

        vectorstore.add_documents(chunks)

        return f"""
✅ Knowledge Uploaded Successfully!

📄 File:
{os.path.basename(path)}

🧠 Chunks Stored:
{len(chunks)}

🎌 Sensei learned from this file!
"""

    except Exception as e:

        return f"❌ Error:\n{str(e)}"

# =========================================================
# 🈶 KANJI DATABASE
# =========================================================

KANJI_DB = {

    "食": {
        "meaning": "eat / food",
        "onyomi": "ショク",
        "kunyomi": "たべる",
        "examples": [
            "食べる (taberu) = to eat",
            "食堂 (shokudou) = cafeteria"
        ]
    },

    "水": {
        "meaning": "water",
        "onyomi": "スイ",
        "kunyomi": "みず",
        "examples": [
            "水曜日 = Wednesday",
            "水 = water"
        ]
    },

    "火": {
        "meaning": "fire",
        "onyomi": "カ",
        "kunyomi": "ひ",
        "examples": [
            "火山 = volcano",
            "火 = fire"
        ]
    },

    "日": {
        "meaning": "sun/day",
        "onyomi": "ニチ",
        "kunyomi": "ひ",
        "examples": [
            "日本 = Japan",
            "日曜日 = Sunday"
        ]
    }
}

# =========================================================
# 🈶 KANJI HELPER
# =========================================================

def kanji_helper(message):

    for kanji in KANJI_DB:

        if kanji in message:

            data = KANJI_DB[kanji]

            response = f"""
# 🈶 Kanji Explanation

## {kanji}

### Meaning
{data['meaning']}

### Onyomi
{data['onyomi']}

### Kunyomi
{data['kunyomi']}

### Examples
"""

            for ex in data["examples"]:

                response += f"\n• {ex}"

            return response

    return None

# =========================================================
# 🎯 QUIZ GENERATOR
# =========================================================

def generate_quiz():

    quizzes = [

        {
            "q": "What does 食べる mean?",
            "a": "To Eat"
        },

        {
            "q": "What is 水?",
            "a": "Water"
        },

        {
            "q": "Which particle marks the topic?",
            "a": "は (wa)"
        },

        {
            "q": "What is 日本?",
            "a": "Japan"
        }
    ]

    q = random.choice(quizzes)

    return f"""
# 🎯 Mini JLPT Quiz

## Question
{q['q']}

## Answer
{q['a']}
"""

# =========================================================
# 💬 CHAT FUNCTION
# =========================================================

def japanese_chat(message, history):

    if "quiz" in message.lower():

        return generate_quiz()

    kanji_result = kanji_helper(message)

    if kanji_result:

        return kanji_result

    try:

        result = qa_chain.invoke({

            "question":
            SYSTEM_PROMPT + "\nUser: " + message
        })

        answer = result["answer"]

        sources = result.get(
            "source_documents",
            []
        )

        if len(sources) > 0:

            answer += "\n\n📚 Sources Used:\n"

            used = set()

            for doc in sources:

                source = os.path.basename(
                    doc.metadata.get(
                        "source",
                        "document"
                    )
                )

                if source not in used:

                    answer += f"\n• {source}"

                    used.add(source)

        return answer

    except Exception as e:

        return f"❌ Error:\n{str(e)}"

# =========================================================
# 🎨 PREMIUM CSS
# =========================================================

custom_css = """

@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap');

body {

    font-family: 'Poppins', sans-serif;

    background:
    linear-gradient(
        135deg,
        #020617,
        #0f172a,
        #111827
    );
}

.gradio-container {

    background:
    linear-gradient(
        135deg,
        #020617,
        #0f172a,
        #111827
    );

    color: white;
}

.main-title {

    text-align: center;

    font-size: 58px;

    font-weight: 700;

    background:
    linear-gradient(
        90deg,
        #60a5fa,
        #a78bfa,
        #f472b6
    );

    -webkit-background-clip: text;

    -webkit-text-fill-color: transparent;

    margin-bottom: 10px;
}

.subtitle {

    text-align: center;

    font-size: 18px;

    color: #cbd5e1;

    margin-bottom: 15px;
}

.small-subtitle {

    text-align: center;

    color: #94a3b8;

    font-size: 14px;

    margin-bottom: 30px;
}

.card {

    background: rgba(255,255,255,0.05);

    border-radius: 28px;

    padding: 22px;

    backdrop-filter: blur(14px);

    border: 1px solid rgba(255,255,255,0.08);

    box-shadow:
    0 8px 32px rgba(0,0,0,0.35);
}

button {

    background:
    linear-gradient(
        90deg,
        #6366f1,
        #8b5cf6
    ) !important;

    border: none !important;

    color: white !important;

    border-radius: 18px !important;

    font-weight: bold !important;

    transition: 0.3s !important;
}

button:hover {

    transform: scale(1.02);

    opacity: 0.95 !important;
}

textarea {

    font-size: 16px !important;
}

footer {

    visibility: hidden;
}
"""

# =========================================================
# 🌐 UI
# =========================================================

with gr.Blocks(css=custom_css) as demo:

    gr.Markdown("""

<div class="main-title">
🇯🇵 AI Japanese Sensei Ultra
</div>

<div class="subtitle">
Your Anime-Inspired AI Japanese Learning Assistant
</div>

<div class="small-subtitle">
Powered By Gemini • LangChain • ChromaDB • RAG AI
</div>

""")

    with gr.Row(equal_height=True):

        # =================================================
        # LEFT PANEL
        # =================================================

        with gr.Column(scale=1, min_width=320):

            gr.Markdown("""

<div class="card">

# 📚 Knowledge Upload

Upload:
- JLPT PDFs
- Grammar Notes
- Vocabulary Lists
- Anime Notes

</div>

""")

            file_input = gr.File(
                label="Upload PDF / TXT / MD"
            )

            upload_output = gr.Textbox(
                label="Upload Status",
                interactive=False,
                lines=6
            )

            upload_btn = gr.Button(
                "🚀 Upload To Sensei"
            )

            upload_btn.click(
                fn=process_document,
                inputs=file_input,
                outputs=upload_output
            )

            gr.Markdown("""

<div class="card">

# ✨ Features

✅ AI Tutor  
✅ Kanji Teacher  
✅ Anime Japanese  
✅ JLPT Learning  
✅ Semantic Search  
✅ Quiz Generator  
✅ Memory Chat  
✅ PDF Knowledge Base  
✅ RAG AI System  

</div>

""")

        # =================================================
        # RIGHT PANEL
        # =================================================

        with gr.Column(scale=4):

            gr.Markdown("""

<div class="card">

# 💬 Chat With Sensei

Try:
- Explain て-form
- Teach me 食 kanji
- Generate N5 quiz
- Explain:
  大丈夫だよ

</div>

""")

            gr.ChatInterface(

                fn=japanese_chat,

                chatbot=gr.Chatbot(
                    height=520
                ),

                textbox=gr.Textbox(
                    placeholder="✨ Ask your Japanese Sensei anything...",
                    container=False,
                    lines=2,
                    max_lines=4
                )
            )

# =========================================================
# 🚀 START
# =========================================================

if __name__ == "__main__":

    print("\n🚀 Starting AI Japanese Sensei Ultra...\n")

    demo.launch(
        share=True
    )