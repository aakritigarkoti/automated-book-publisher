# 📚 Automated Book Chapter Spinner – Softnerve AI Assignment

This project implements an **Automated Book Publication Workflow** for chapter-level content transformation using web scraping and AI-driven rewriting. It is developed in response to the **Softnerve AI Evaluation Assignment (Deadline: 5 August, 2025)**.

---

## ✅ Objective

> Create a system that:
- Fetches content from a web URL (chapter of a book)
- Applies an AI-driven "spin" to the text
- Allows human refinement through file editing

---

## 💡 Features

- 🔍 **Web Scraping & Screenshot**: Extracts chapter content and takes a screenshot using Playwright from [Wikisource - The Gates of Morning, Book 1, Chapter 1](https://en.wikisource.org/wiki/The_Gates_of_Morning/Book_1/Chapter_1)
- 📝 **AI Writing (Spinning)**: Uses LLM prompts to rewrite chapter content in creative tone
- 🧠 **Human-in-the-Loop**: Manual refinement of AI output saved as `human_edited.txt`
- 📂 **Clean Output**: Files saved as:
  - `scraped_chapter.txt`
  - `spun_chapter.txt`
  - `human_edited.txt`
  - `screenshot.png`

---

## 🛠️ Technologies Used

| Tool / Technology | Purpose |
|-------------------|---------|
| **Python** | Core programming language |
| **Playwright** | Headless browser automation for web scraping and screenshots |
| **OpenAI (LLM prompt)** | AI-powered content rewriting |
| **Text file I/O** | Save raw, AI-generated, and edited outputs |

---

## 🚫 Technologies Excluded (With Reasons)

| Excluded Tech | Reason |
|---------------|--------|
| **ChromaDB** | Not required for static chapter processing and no semantic versioning |
| **RL Search Algorithm** | Reinforcement Learning reward logic was out-of-scope |
| **Agentic API** | Not used as multiple voice-based AI agents weren't required in this implementation |

---

## 📁 Project Structure

├── scrape.py # Scrapes content and saves screenshot via Playwright
├── spin_writer.py # Spins the scraped chapter using AI (e.g., OpenAI/Gemini)
├── data/
│ ├── scraped_chapter.txt
│ ├── spun_chapter.txt
│ ├── human_edited.txt
│ └── screenshot.png
├── README.md # This file

yaml
Copy
Edit

---

## 🚀 How to Run

1. Clone the repository:
   ```bash
   git clone <your-repo-url>
   cd <your-repo-folder>
Install dependencies:

bash
Copy
Edit
pip install -r requirements.txt
playwright install
Run scraping script:

bash
Copy
Edit
python scrape.py
Run spin_writer:

bash
Copy
Edit
python spin_writer.py
Manually open spun_chapter.txt, improve content, and save as human_edited.txt.

🔐 Disclaimer
This assignment was completed independently and ethically.

Only required AI tools were used, with full understanding of the logic and no plagiarism.

Reinforcement Learning and multi-agent orchestration were not included due to scope limits.



## 👩‍💻 Author

Aakriti – Student, builder, and aspiring AI/ML engineer 🌸

---
