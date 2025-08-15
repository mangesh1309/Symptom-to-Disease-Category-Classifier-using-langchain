# 🩺 Symptom-to-Disease-Category Classifier using Gemini & LangChain

A Python-based **medical triage assistant** that classifies user-reported symptoms into predefined medical categories using **Google Gemini LLM** and **LangChain**.

The system takes **natural language descriptions** of symptoms and maps them to categories like:

- Cardiology
- Orthopedics
- Dermatology
- Neurology
- Psychiatry
- Pulmonology
- Gastroenterology
- General Medicine
- Can't say

---

## 🚀 Features
- **LLM-powered classification** using Google Gemini (`gemini-2.5-pro`)
- **Structured output parsing** with LangChain’s `EnumOutputParser` for safe, predictable results
- **Prompt engineering with few-shot examples** for consistent category mapping
- **Automatic cleaning** of LLM output to avoid parsing errors
- **Fallback handling** — outputs `"Can't say"` for unclear or ambiguous cases
- **Modular architecture** with separate files for prompts, models, and utilities

---

## 🛠 Tech Stack
- **Python 3.11+**
- [LangChain](https://www.langchain.com/)
- [Google Generative AI](https://ai.google.dev/)
- [python-dotenv](https://pypi.org/project/python-dotenv/)

---

## 📦 Installation

1. **Clone the repository**
```bash
git clone https://github.com/your-username/disease-category-classifier.git
cd disease-category-classifier
```

2. **Create a virtual environment**
```bash
python -m venv venv
source venv/bin/activate      # On macOS/Linux
venv\Scripts\activate         # On Windows
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Set up environment variables**
Create a `.env` file in the project root and add:
```env
GOOGLE_API_KEY=your_gemini_api_key
```

---

## ▶️ Usage
Run the application:
```bash
python main.py
```

Example:
```
Enter your symptoms: I have had chest tightness and shortness of breath for two days.

Output:
Cardiology
```

---

## 📂 Project Structure
```
├── main.py           # Entry point — builds the chain and runs classification
├── prompts.py        # Prompt template for the LLM
├── models.py         # Enum of medical categories
├── utils.py          # Helper functions (output cleaning, etc.)
├── requirements.txt  # Python dependencies
├── .env.example      # Example environment file
└── README.md         # Project documentation
```

---

## 🔮 Future Enhancements
- Multi-label classification for overlapping symptoms
- Integration with doctor recommendation API
- Web-based interface (FastAPI or Streamlit)

---

## ⚠️ Disclaimer
This project is for **educational and demonstration purposes only**.  
It is **not** a medical diagnostic tool and should **not** be used for actual medical decision-making.  
Always consult a licensed healthcare professional for medical advice.

---

## 📜 License
This project is licensed under the [MIT License](LICENSE).
