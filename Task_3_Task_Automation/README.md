# Task 3: Task Automation with Python Scripts

**CodeAlpha Python Programming Internship**

A Python automation toolkit designed to automate common, real-world repetitive tasks: organizing files, extracting contact data, and scraping web page metadata.

---

## 📌 Project Overview

This project addresses the requirement to automate small, repetitive real-life tasks using Python scripting. To demonstrate a well-rounded and versatile automation skillset, the script implements **all three** project ideas highlighted in the task specifications:

1. **File Automation (`os`, `shutil`):**
   - Automatically scans a source folder for `.jpg` and `.jpeg` images.
   - Moves (or copies) them into an organized target directory.
   - Prevents file loss with automatic renaming collision handling.
   - Filters out non-matching file formats (e.g., `.pdf`, `.txt`, `.docx`).

2. **Regex & Text Data Automation (`re`, file handling):**
   - Parses text files containing unstructured raw text.
   - Utilizes regex to identify, clean, and extract valid email addresses.
   - De-duplicates addresses, sorts them alphabetically, and writes a clean report to a target file.

3. **Web Scraping Automation (`requests`, `urllib`, file handling):**
   - Connects to web endpoints and retrieves HTML documents.
   - Parses the `<title>` tag using pattern matching.
   - Logs extracted page titles alongside timestamps and target URLs.

---

## 🛠️ Key Concepts & Libraries Used

| Library / Concept | Role in Automation |
| :--- | :--- |
| `os` | Path manipulation (`os.path.join`, `os.path.splitext`), directory creation (`os.makedirs`), and directory listing (`os.listdir`). |
| `shutil` | High-level file management operations (`shutil.move`, `shutil.copy2`, `shutil.rmtree`). |
| `re` | Regular expressions for robust email parsing (`re.compile`, `findall`) and `<title>` extraction. |
| `requests` / `urllib` | Sending HTTP GET requests and handling responses (with automatic standard library fallback). |
| File Handling | Safe resource handling via `with open(...)` context managers, encoding support (`utf-8`). |
| `argparse` | Providing both interactive menu execution and scriptable CLI flags. |

---

## 📁 Project Structure

```text
Task_3_Task_Automation/
├── task_automation.py       # Main automation script (CLI + Interactive)
├── sample_data/             # Pre-configured test datasets
│   ├── raw_images/          # Sample images (.jpg, .jpeg) & non-images (.txt)
│   │   ├── sunset.jpg
│   │   ├── mountains.jpg
│   │   ├── profile.jpeg
│   │   └── notes.txt
│   └── sample_contacts.txt  # Sample text file containing email addresses
└── README.md                # Task 3 documentation
```

---

## 🚀 How to Run

### 1. Interactive Menu Mode (Easiest)
Run the script directly without any arguments to open the interactive console menu:

```bash
python Task_3_Task_Automation/task_automation.py
```

You will see:
```text
============================================================
          CODEALPHA TASK AUTOMATION SUITE          
============================================================
 1. Move all .jpg files from a folder to another
 2. Extract all email addresses from a text file
 3. Scrape webpage title and save to log
 4. Run automated end-to-end demo
 5. Exit
============================================================
Enter choice (1-5):
```

---

### 2. Automated End-to-End Demonstration
Run the built-in demo to see all 3 tasks executed automatically with mock data:

```bash
python Task_3_Task_Automation/task_automation.py --demo
```

---

### 3. Command Line Interface (CLI) Usage

#### A. Move all `.jpg` files:
```bash
python Task_3_Task_Automation/task_automation.py --move-jpg --source Task_3_Task_Automation/sample_data/raw_images --dest Task_3_Task_Automation/organized_images
```

#### B. Extract email addresses:
```bash
python Task_3_Task_Automation/task_automation.py --extract-emails --input-file Task_3_Task_Automation/sample_data/sample_contacts.txt --output-file extracted_contacts.txt
```

#### C. Scrape webpage title:
```bash
python Task_3_Task_Automation/task_automation.py --scrape-title --url https://example.com --output-file scraped_titles.txt
```

---

## 📊 Sample Output Demonstration

### Email Extraction Output:
```text
# Extracted Emails Report
# Generated: 2026-10-08 19:35:00
# Total Unique Emails: 6
--------------------------------------------------
ankit.singh@codealpha.com
careers@codealpha.tech
evaluation@codealpha.tech
hr@codealpha.tech
info@codealpha.tech
media.relations@codealpha.org
```

---

## 👨‍💻 Author

- **Prince Raj**
- GitHub: [@Pr1nce-Raj](https://github.com/Pr1nce-Raj)
- Organization: CodeAlpha
