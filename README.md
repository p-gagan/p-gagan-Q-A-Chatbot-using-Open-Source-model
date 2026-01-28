# 🤖 Enhanced Q&A Chatbot (Open‑Source LLMs)

An interactive **Q&A Chatbot web application** built with **Streamlit**, **LangChain**, and **Groq-powered open‑source LLMs**. This project allows users to ask questions and receive accurate, concise answers while dynamically controlling model behavior such as temperature and response length.

---

## ✨ Key Features

* 🔹 Uses **open‑source LLMs via Groq API**
* 🔹 Built with **LangChain prompt pipelines**
* 🔹 Adjustable **temperature & max tokens**
* 🔹 Clean and intuitive **Streamlit UI**
* 🔹 Environment‑based API key management
* 🔹 LangSmith tracing enabled for observability

---

## 🧠 How It Works

1. User enters a question in the Streamlit interface
2. A structured system prompt guides the LLM’s behavior
3. LangChain composes a chain:

   * Prompt → Model → Output Parser
4. The selected LLM generates a clear, factual response
5. Output is displayed instantly in the UI

---

## 🗂️ Project Structure

```
📁 Enhanced-QA-Chatbot
│-- app.py               # Streamlit application
│-- requirements.txt     # Python dependencies
│-- .env                 # API keys (not committed)
```

---

## ⚙️ Environment Setup

Create a `.env` file in the project root and add:

```
LANGCHAIN_API_KEY=your_langchain_api_key
GROQ_API_KEY=your_groq_api_key
```

These keys are loaded securely using **python-dotenv**.

---

## 🛠️ Installation

### 1️⃣ Clone the Repository

```bash
git clone <your-repo-url>
cd Enhanced-QA-Chatbot
```

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

```bash
streamlit run app.py
```

The app will open in your default browser.

---

## 🔍 Supported Models

Users can dynamically choose from multiple open‑source models, including:

* `llama-3.1-8b-instant`
* `llama-3.3-70b-versatile`
* `meta-llama/llama-guard-4-12b`
* `openai/gpt-oss-120b`
* `openai/gpt-oss-20b`
* `whisper-large-v3` variants

---

## 🎛️ Adjustable Parameters

* **Temperature** – Controls randomness of responses
* **Max Tokens** – Controls response length

These settings help tailor answers for factual precision or creative exploration.

---

## 📦 Tech Stack

* **Python**
* **Streamlit**
* **LangChain**
* **Groq API**
* **Open‑Source LLMs**
* **LangSmith (Tracing & Monitoring)**

---

## 🔐 Best Practices Followed

* No hard‑coded API keys
* Honest responses (no hallucinations)
* Clear system‑prompt constraints
* Modular and readable code structure

---

## 🚀 Future Enhancements

* Chat history & memory
* Document‑based Q&A (RAG)
* User authentication
* UI enhancements

---

## ❤️ Contributions

Contributions, suggestions, and improvements are welcome! Feel free to fork and submit a pull request.

---

## 📜 License

Open‑source project — free to use, learn from, and extend.

---

### 🌟 If you’re interested in **LLMs, LangChain, or applied AI**, this project is a great starting point!
