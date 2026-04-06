# bioexpression-buddy-chatbot

# 🧬 BioExpression Buddy

**BioExpression Buddy** is a beginner-friendly chatbot for biology and bioinformatics students. It explains core gene expression concepts using plain-language answers inspired by the [Gene expression dataset (Golub et al.)](https://www.kaggle.com/datasets/crawford/gene-expression) on Kaggle [web:39][web:120].

## 🎯 Purpose
Helps students understand:
- What gene expression means
- Key terms like microarray, fold change, upregulated/downregulated
- Basic bioinformatics study concepts

**Not for medical advice** — purely educational! [web:119][web:122]

## 🚀 Quick Start

1. **Clone the repo:**
   ```bash
   git clone https://github.com/ashnal4360/bioexpression-buddy-chatbot.git
   cd bioexpression-buddy-chatbot
   ```

2. **Set up virtual environment:**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate  # Mac/Linux
   # .venv\Scripts\activate    # Windows
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the chatbot:**
   ```bash
   python chatbot.py
   ```

5. **Open your browser** to `http://127.0.0.1:7860`

**That's it!** Chat away with questions like:
- "What is gene expression?"
- "Explain fold change"
- "What does upregulated mean?" [web:52][web:74]

## 📱 Try it live (temporary)
Run `demo.launch(share=True)` in `chatbot.py` for a public link (72 hours) [web:52].

## 🛠️ Tech Stack
- **Python 3.12+**
- **Gradio** (chat interface)
- **Pandas** (future data handling)
- **NLTK** (text processing)

See `requirements.txt` for versions.

## 🤖 How it works
Rule-based matching:
1. User asks question
2. Bot finds keywords
3. Returns educational response

Clean, simple, and easy to extend.

## 📄 Problem Statement
**BioExpression Buddy is a beginner-friendly chatbot for biology and bioinformatics students that explains gene expression concepts, interprets basic dataset terms, and supports study questions using plain-language answers tied to the Gene expression dataset (Golub et al.) on Kaggle.** [web:39][web:120]

## 🔧 Development
- Edit `get_response()` in `chatbot.py` to add new Q&A pairs
- Test with `python chatbot.py`
- Commit: `git add . && git commit -m "update" && git push`

## 📝 License
MIT License — see `LICENSE` [web:47].

## 🙏 Acknowledgments
- [Gradio](https://gradio.app) for the amazing chat UI [web:52][web:55]
- [Kaggle Gene Expression Dataset](https://www.kaggle.com/datasets/crawford/gene-expression) for inspiration [web:39]

---
**Made with ❤️ for bioinformatics students**
