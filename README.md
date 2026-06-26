# 🏦 ABC Bank FAQ Chatbot

**CodeAlpha AI Internship — Task 2**

An AI-powered FAQ Chatbot developed using **Python, Streamlit, NLTK, TF-IDF, and Cosine Similarity**. The chatbot answers banking-related questions by finding the most relevant answer from a CSV-based FAQ dataset.

---

# ✨ Features

* 🏦 100+ Banking Frequently Asked Questions
* 🤖 AI-powered FAQ Chatbot
* 🧠 NLP Text Preprocessing using NLTK
* 🔍 TF-IDF Vectorization
* 📊 Cosine Similarity Matching
* 💬 Interactive Streamlit Chat Interface
* 📝 Chat History
* 💡 Popular Question Suggestions
* 📂 CSV-based FAQ Dataset
* ⚡ Fast and Accurate Responses

---

# 🛠️ Tech Stack

| Component            | Technology   | Purpose                    |
| -------------------- | ------------ | -------------------------- |
| Programming Language | Python 3.x   | Core Development           |
| Web Framework        | Streamlit    | Interactive User Interface |
| NLP Library          | NLTK         | Text Preprocessing         |
| Machine Learning     | Scikit-learn | TF-IDF & Cosine Similarity |
| Data Handling        | Pandas       | Reading FAQ CSV Dataset    |

---

# ⚙️ How It Works

### Step 1 — Load FAQ Dataset

The chatbot loads banking FAQs from **faq.csv**.

### Step 2 — NLP Preprocessing

Both user questions and FAQ questions are preprocessed using NLTK.

The preprocessing includes:

* Convert text to lowercase
* Tokenize text
* Remove punctuation
* Remove stopwords

### Step 3 — TF-IDF Vectorization

The cleaned questions are converted into numerical vectors using TF-IDF.

### Step 4 — Cosine Similarity

The chatbot compares the user's question with all FAQ questions and calculates similarity scores.

### Step 5 — Best Match

The FAQ with the highest similarity score is selected, and its answer is displayed to the user.

---

# 🚀 How to Run

### Step 1 — Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 2 — Run the Application

```bash
streamlit run app.py
```

### Step 3 — Open in Browser

```text
http://localhost:8501
```

---

# 📁 Project Structure

```text
ABC-Bank-FAQ-Chatbot/
│
├── app.py
├── faq.csv
├── requirements.txt
└── README.md
```

---

# 💬 Sample Interaction

**User:**

> How can I open a bank account?

**Bot:**

> You can open a bank account by visiting your nearest ABC Bank branch with a valid CNIC, proof of address, and the required documents.

---

**User:**

> How do I reset my ATM PIN?

**Bot:**

> You can reset your ATM PIN through any ABC Bank ATM or by visiting your nearest branch with your debit card and identity verification.

---

# 🎯 Learning Outcomes

This project helped me learn:

* Natural Language Processing (NLP)
* Text Preprocessing using NLTK
* TF-IDF Vectorization
* Cosine Similarity
* Streamlit Web Application Development
* CSV Data Handling with Pandas
* Building an Interactive AI Chatbot

---

# 🔮 Future Enhancements

* 🤖 Integrate Large Language Models (LLMs)
* 🌍 Multi-language Support
* 🎤 Voice-based Chatbot
* ☁️ Database Integration
* 📊 Chat Analytics Dashboard
* 🔐 User Authentication
* 📱 Mobile-Friendly Interface

---

# 🙏 Acknowledgements

This project was developed as part of the **CodeAlpha Artificial Intelligence Internship**.

Special thanks to **CodeAlpha** for providing this learning opportunity.

---

# 👩‍💻 Author

**Eisha younas**

⭐ If you found this project helpful, please consider giving it a star on GitHub.

**#CodeAlpha #Python #AI #NLP #Streamlit #MachineLearning #ScikitLearn #Chatbot #GitHub**
