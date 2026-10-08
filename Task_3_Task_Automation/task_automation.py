"""
CodeAlpha Python Programming Internship
Task 3: Task Automation with Python Scripts

Author: Prince Raj
Description:
    A modular Python task automation toolkit covering real-life repetitive tasks:
    1. File Automation: Move all .jpg image files from a source folder to a destination folder.
    2. Text & Regex Automation: Extract all email addresses from a .txt file and save to another file.
    3. Web Scraping Automation: Fetch the title of a webpage and save it with metadata to a log file.

Key Concepts Used:
    - os (directory navigation, path manipulation, file listing)
    - shutil (file moving and copying)
    - re (regular expressions for email extraction and HTML parsing)
    - requests / urllib.request (HTTP requests for web scraping)
    - file handling (reading, writing, appending files with context managers)
"""

import argparse
import datetime
import os
import re
import shutil
import sys
from typing import List, Optional

# Attempt to import requests; if not available, fallback to urllib.request
try:
    import requests
    REQUESTS_AVAILABLE = True
except ImportError:
    import urllib.request
    REQUESTS_AVAILABLE = False


# ============================================================================
# 1. FILE AUTOMATION: MOVE .JPG FILES
# ============================================================================

def move_jpg_files(source_dir: str, destination_dir: str, copy_only: bool = False) -> List[str]:
    """
    Finds all .jpg (and .jpeg) files in source_dir and moves (or copies) them
    to destination_dir. Prevents overwriting by renaming conflicts.

    Returns the list of moved/copied file paths.
    """
    if not os.path.isdir(source_dir):
        raise FileNotFoundError(f"Source directory does not exist: {source_dir}")

    os.makedirs(destination_dir, exist_ok=True)
    processed_files: List[str] = []

    # Case-insensitive check for .jpg and .jpeg
    valid_extensions = {".jpg", ".jpeg"}

    for filename in sorted(os.listdir(source_dir)):
        source_path = os.path.join(source_dir, filename)

        if not os.path.isfile(source_path):
            continue

        name, ext = os.path.splitext(filename)
        if ext.lower() in valid_extensions:
            dest_path = os.path.join(destination_dir, filename)

            # Avoid collision if destination file already exists
            counter = 1
            while os.path.exists(dest_path):
                dest_path = os.path.join(destination_dir, f"{name}_{counter}{ext}")
                counter += 1

            if copy_only:
                shutil.copy2(source_path, dest_path)
                action = "Copied"
            else:
                shutil.move(source_path, dest_path)
                action = "Moved"

            processed_files.append(dest_path)
            print(f"[+] {action}: '{filename}' -> '{os.path.basename(dest_path)}'")

    return processed_files


# ============================================================================
# 2. REGEX & TEXT AUTOMATION: EXTRACT EMAIL ADDRESSES
# ============================================================================

# Robust regex pattern matching email addresses ending with an alphanumeric char
EMAIL_REGEX = re.compile(r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]*[a-zA-Z0-9]")


def extract_emails_from_file(input_file: str, output_file: str) -> List[str]:
    """
    Extracts all unique email addresses from an input text file and writes
    them sorted to an output file.

    Returns the list of discovered unique emails.
    """
    if not os.path.isfile(input_file):
        raise FileNotFoundError(f"Input file does not exist: {input_file}")

    with open(input_file, "r", encoding="utf-8", errors="ignore") as f:
        content = f.read()

    # Find all matching emails
    raw_matches = EMAIL_REGEX.findall(content)

    # Clean, lower-case, strip any punctuation, and de-duplicate
    cleaned_emails = set()
    for email in raw_matches:
        cleaned = email.strip().strip(".,;:!?()[]'\"").lower()
        if "@" in cleaned and "." in cleaned.split("@")[1]:
            cleaned_emails.add(cleaned)

    unique_emails = sorted(list(cleaned_emails))

    output_dir = os.path.dirname(output_file)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)

    with open(output_file, "w", encoding="utf-8") as f:
        f.write("# Extracted Emails Report\n")
        f.write(f"# Generated: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"# Total Unique Emails: {len(unique_emails)}\n")
        f.write("-" * 50 + "\n")
        for email in unique_emails:
            f.write(f"{email}\n")

    print(f"[+] Successfully extracted {len(unique_emails)} email(s) to '{output_file}'.")
    return unique_emails


# ============================================================================
# 3. WEB SCRAPING AUTOMATION: SCRAPE WEBPAGE TITLE
# ============================================================================

TITLE_REGEX = re.compile(r"<title[^>]*>(.*?)</title>", re.IGNORECASE | re.DOTALL)


def scrape_webpage_title(url: str, output_file: Optional[str] = None) -> str:
    """
    Fetches the HTML of the given URL, extracts the <title> tag, and optionally
    appends the scraped title with a timestamp to output_file.

    Returns the extracted title string.
    """
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) CodeAlpha-Internship-Automation/1.0"
    }

    print(f"[*] Requesting URL: {url}")
    html_content = ""

    if REQUESTS_AVAILABLE:
        resp = requests.get(url, headers=headers, timeout=10)
        resp.raise_for_status()
        html_content = resp.text
    else:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=10) as response:
            html_content = response.read().decode("utf-8", errors="ignore")

    match = TITLE_REGEX.search(html_content)
    if match:
        title = match.group(1).strip()
        # Collapse multi-line titles or excessive whitespace
        title = " ".join(title.split())
    else:
        title = "No <title> tag found"

    print(f"[+] Scraped Page Title: '{title}'")

    if output_file:
        output_dir = os.path.dirname(output_file)
        if output_dir:
            os.makedirs(output_dir, exist_ok=True)

        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(output_file, "a", encoding="utf-8") as f:
            f.write(f"[{timestamp}] URL: {url}\n")
            f.write(f"            Title: {title}\n")
            f.write("-" * 60 + "\n")

        print(f"[+] Saved title entry to '{output_file}'.")

    return title


# ============================================================================
# 4. AUTOMATED DEMO MODE
# ============================================================================

def run_automated_demo(base_dir: str = ".") -> None:
    """
    Creates temporary sample directories/files and executes all three automation
    tasks to demonstrate functionality automatically.
    """
    print("\n" + "=" * 65)
    print("      RUNNING COMPLETE TASK AUTOMATION DEMOSTRATION      ")
    print("=" * 65)

    demo_root = os.path.join(base_dir, "demo_output")
    source_images = os.path.join(demo_root, "raw_camera_uploads")
    target_images = os.path.join(demo_root, "organized_photos")
    sample_text_file = os.path.join(demo_root, "inbox_sample.txt")
    email_output_file = os.path.join(demo_root, "extracted_contacts.txt")
    web_log_file = os.path.join(demo_root, "scraped_titles_log.txt")

    # Clean & setup demo environment
    if os.path.exists(demo_root):
        shutil.rmtree(demo_root)
    os.makedirs(source_images, exist_ok=True)

    print("\n--- [Demo 1/3] File Automation: Moving .jpg Files ---")
    # Create sample files (including non-jpg to verify filtering)
    sample_files = [
        "nature_vacation.jpg",
        "family_portrait.jpeg",
        "scenery_mountain.jpg",
        "project_report.pdf",
        "readme_notes.txt",
    ]
    for sf in sample_files:
        with open(os.path.join(source_images, sf), "w", encoding="utf-8") as f:
            f.write(f"Binary dummy header for {sf}\n")

    print(f"Created {len(sample_files)} sample files in '{source_images}'.")
    moved = move_jpg_files(source_images, target_images)
    print(f"Result: {len(moved)} image file(s) moved to '{target_images}'.")

    print("\n--- [Demo 2/3] Regex Automation: Email Extraction ---")
    sample_text = """
    Hello CodeAlpha Team,
    For general questions reach us at contact@codealpha.tech.
    Technical inquiries should go to support@codealpha.tech or dev.lead@codealpha.com.
    Career opportunities: careers@codealpha.tech.
    Testing duplicate filtering: support@codealpha.tech is repeated.
    Invalid examples: random-word, test@.com, @domain.org.
    """
    with open(sample_text_file, "w", encoding="utf-8") as f:
        f.write(sample_text)

    emails = extract_emails_from_file(sample_text_file, email_output_file)
    print(f"Discovered unique emails: {emails}")

    print("\n--- [Demo 3/3] Web Scraping Automation: Page Title Extraction ---")
    demo_url = "https://example.com"
    try:
        title = scrape_webpage_title(demo_url, web_log_file)
        print(f"Page title captured: {title}")
    except Exception as e:
        print(f"[!] Web scraping note: Could not reach {demo_url} ({e}).")
        with open(web_log_file, "a", encoding="utf-8") as f:
            f.write(f"Offline fallback entry for {demo_url}\n")

    print("\n" + "=" * 65)
    print("      ALL AUTOMATION DEMOS COMPLETED SUCCESSFULLY!      ")
    print("=" * 65)


# ============================================================================
# 5. INTERACTIVE CLI MENU
# ============================================================================

def interactive_menu() -> None:
    """Provides a user-friendly interactive terminal menu."""
    while True:
        print("\n" + "=" * 60)
        print("          CODEALPHA TASK AUTOMATION SUITE          ")
        print("=" * 60)
        print(" 1. Move all .jpg files from a folder to another")
        print(" 2. Extract all email addresses from a text file")
        print(" 3. Scrape webpage title and save to log")
        print(" 4. Run automated end-to-end demo")
        print(" 5. Exit")
        print("=" * 60)

        try:
            choice = input("Enter choice (1-5): ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nExiting. Goodbye!")
            break

        if choice == "1":
            src = input("Enter source folder path: ").strip()
            dst = input("Enter destination folder path: ").strip()
            try:
                moved = move_jpg_files(src, dst)
                print(f"[+] Total files moved: {len(moved)}")
            except Exception as e:
                print(f"[!] Error: {e}")

        elif choice == "2":
            in_file = input("Enter path to input text file: ").strip()
            out_file = input("Enter path to output file (default: extracted_emails.txt): ").strip()
            if not out_file:
                out_file = "extracted_emails.txt"
            try:
                emails = extract_emails_from_file(in_file, out_file)
                print(f"[+] Successfully extracted {len(emails)} unique emails.")
            except Exception as e:
                print(f"[!] Error: {e}")

        elif choice == "3":
            url = input("Enter webpage URL (default: https://example.com): ").strip()
            if not url:
                url = "https://example.com"
            out_file = input("Enter log file path (default: scraped_titles.txt): ").strip()
            if not out_file:
                out_file = "scraped_titles.txt"
            try:
                title = scrape_webpage_title(url, out_file)
                print(f"[+] Extracted Title: {title}")
            except Exception as e:
                print(f"[!] Error: {e}")

        elif choice == "4":
            run_automated_demo()

        elif choice == "5":
            print("\nThank you for using Task Automation Suite. Goodbye!")
            break

        else:
            print("[!] Invalid option. Please enter a number between 1 and 5.")


def parse_arguments() -> argparse.Namespace:
    """Parses command-line arguments."""
    parser = argparse.ArgumentParser(
        description="CodeAlpha Task Automation Suite: Automate file sorting, email extraction, and web title scraping."
    )
    parser.add_argument("--demo", action="store_true", help="Run automated end-to-end demo")
    parser.add_argument("--move-jpg", action="store_true", help="Move all .jpg files from source to destination")
    parser.add_argument("--source", type=str, help="Source directory for file moving")
    parser.add_argument("--dest", type=str, help="Destination directory for file moving")

    parser.add_argument("--extract-emails", action="store_true", help="Extract email addresses from a file")
    parser.add_argument("--input-file", type=str, help="Input text file path for email extraction")
    parser.add_argument("--output-file", type=str, help="Output destination for extracted emails or scraped titles")

    parser.add_argument("--scrape-title", action="store_true", help="Scrape webpage title")
    parser.add_argument("--url", type=str, help="Webpage URL to scrape")

    return parser.parse_args()


def main() -> None:
    args = parse_arguments()

    # CLI flag execution
    if args.demo:
        run_automated_demo()
        return

    if args.move_jpg:
        if not args.source or not args.dest:
            print("[!] Both --source and --dest must be specified with --move-jpg.")
            sys.exit(1)
        move_jpg_files(args.source, args.dest)
        return

    if args.extract_emails:
        if not args.input_file:
            print("[!] --input-file must be specified with --extract-emails.")
            sys.exit(1)
        output = args.output_file or "extracted_emails.txt"
        extract_emails_from_file(args.input_file, output)
        return

    if args.scrape_title:
        if not args.url:
            print("[!] --url must be specified with --scrape-title.")
            sys.exit(1)
        output = args.output_file or "scraped_titles.txt"
        scrape_webpage_title(args.url, output)
        return

    # Default to interactive menu if no command line arguments given
    interactive_menu()


if __name__ == "__main__":
    main()
