# CodeAlpha - Python Programming Internship

Welcome to the **CodeAlpha Python Programming Internship** repository. This repository contains solutions developed for the assigned internship tasks adhering strictly to all requirements and best practices.

---

## 📌 Intern & Project Information

- **Intern Name:** Prince Raj
- **Internship Domain:** Python Programming
- **Organization:** [CodeAlpha](https://www.codealpha.tech)
- **Repository:** [Pr1nce-Raj/codealpha_tasks](https://github.com/Pr1nce-Raj/codealpha_tasks)

---

## 📂 Repository Structure

The repository is organized into distinct directories for each task:

```text
codealpha_tasks/
├── .gitignore
├── README.md                          # Main repository documentation
│
├── Task_1_Hangman_Game/               # Task 1: Word Guessing Game
│   ├── hangman.py                     # Main game script
│   └── README.md                      # Task 1 detailed documentation
│
└── Task_3_Task_Automation/            # Task 3: Task Automation Suite
    ├── task_automation.py             # Automation script (CLI & Interactive)
    ├── sample_data/                   # Demo files for immediate testing
    │   ├── raw_images/                # Sample image files (.jpg, .jpeg) & non-images
    │   │   ├── sunset.jpg
    │   │   ├── mountains.jpg
    │   │   ├── profile.jpeg
    │   │   └── notes.txt
    │   └── sample_contacts.txt        # Sample text file with emails
    └── README.md                      # Task 3 detailed documentation
```

---

## 📋 Task Summaries

### 🎮 [Task 1: Hangman Game](./Task_1_Hangman_Game)
- **Objective:** Build a text-based Hangman game where the player guesses a secret word one letter at a time.
- **Scope & Features:**
  - 5 predefined words (`PYTHON`, `DEVELOPER`, `HANGMAN`, `ALGORITHM`, `INTERNSHIP`).
  - Maximum of 6 incorrect guesses allowed.
  - Interactive ASCII visual representation of the gallows and hangman progression.
  - Robust input sanitization (single character check, case-insensitivity, prevents duplicate guess penalties).
  - Multi-round scoreboard tracking and replay feature.
- **Key Concepts:** `random`, `while` loop, `if-elif-else`, `strings`, `lists`.

### ⚙️ [Task 3: Task Automation with Python Scripts](./Task_3_Task_Automation)
- **Objective:** Automate small, repetitive real-world tasks using Python.
- **Implemented Automation Features:**
  1. **Image File Organizer:** Automatically scans folders and moves `.jpg`/`.jpeg` files to an organized directory while handling filename collisions and filtering out other formats (`os`, `shutil`).
  2. **Email Extractor:** Extracts, cleans, and de-duplicates email addresses from raw text files and writes a sorted report (`re`, file handling).
  3. **Webpage Title Scraper:** Fetches any web page and extracts its `<title>` tag with timestamped logging (`requests`, `urllib`, file handling).
  4. **Interactive & Automated Demo Modes:** Run tasks via interactive menu, command-line arguments, or a single-command automated demo (`--demo`).
- **Key Concepts:** `os`, `shutil`, `re`, `requests`, `urllib`, file handling, `argparse`.

---

## 🚀 Getting Started & Execution

### Prerequisites
- Python 3.8 or higher installed on your system.
- Standard libraries (`os`, `shutil`, `re`, `urllib`, `random`, `sys`, `argparse`).
- *(Optional)* `requests` for enhanced HTTP scraping:
  ```bash
  pip install requests
  ```

---

### Running Task 1: Hangman Game

From the repository root:
```bash
python Task_1_Hangman_Game/hangman.py
```

---

### Running Task 3: Task Automation Suite

#### 1. Interactive Menu Mode:
```bash
python Task_3_Task_Automation/task_automation.py
```

#### 2. Automated End-to-End Demo:
```bash
python Task_3_Task_Automation/task_automation.py --demo
```

#### 3. CLI Direct Commands:
- **Move JPG files:**
  ```bash
  python Task_3_Task_Automation/task_automation.py --move-jpg --source Task_3_Task_Automation/sample_data/raw_images --dest Task_3_Task_Automation/organized_images
  ```
- **Extract Emails:**
  ```bash
  python Task_3_Task_Automation/task_automation.py --extract-emails --input-file Task_3_Task_Automation/sample_data/sample_contacts.txt --output-file extracted_contacts.txt
  ```
- **Scrape Webpage Title:**
  ```bash
  python Task_3_Task_Automation/task_automation.py --scrape-title --url https://example.com --output-file scraped_titles.txt
  ```

---

## 📜 Verification & Testing

Both tasks have been thoroughly tested on Windows and Unix-compatible environments:
- Hangman game loop and edge case handling verified (repeated inputs, numeric inputs, case variations, win/loss conditions).
- Automation scripts verified for collision handling, directory creation, regex parsing, and offline fallbacks.

---

## 👨‍💻 Author

- **Prince Raj**
- GitHub: [@Pr1nce-Raj](https://github.com/Pr1nce-Raj)
- Email: pr663570@gmail.com
- Organization: CodeAlpha
