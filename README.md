# 📘 PDF Q&A Chatbot

An interactive chatbot built with **LangChain**, **Streamlit**, and **Hugging Face** models.  
This bot allows users to upload a PDF and ask natural language questions, retrieving answers from the document.

---

## 🚀 Features
- Upload any PDF and ask questions about its content.
- Uses **FAISS** vector store for semantic search.
- Hugging Face **LLM** for generating answers.
- Maintains **chat history** for conversational context.
- Simple **Streamlit UI** for interaction.

---

## 🛠️ Tech Stack
- [Python 3.9+](https://www.python.org/)
- [LangChain](https://www.langchain.com/)
- [Streamlit](https://streamlit.io/)
- [FAISS](https://github.com/facebookresearch/faiss)
- [Hugging Face Transformers](https://huggingface.co/)

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the repository
```bash
git clone https://github.com/<your-username>/PDF-QA-Chatbot.git
cd PDF-QA-Chatbot
```
### 2️⃣ Create and activate virtual environment
```bash
python3 -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows
```

### 3️⃣ Install dependencies
```bash
pip install -r requirements.txt
```

### 4️⃣ Setup environment variables
```bash
Create a .env file in the project root:

HUGGINGFACEHUB_API_TOKEN=your_huggingface_token_here
```

### ▶️ Run the Application
```bash
streamlit run bot.py
```

### 📖 Usage

Upload a PDF file.

Enter a question related to the content.

Get AI-powered answers.

See conversation history.

### 🧩 Example

Upload: sample.pdf

Ask: "What is the main conclusion of this paper?"

Bot: "The paper concludes that..."






