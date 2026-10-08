# Task 1: Hangman Game

**CodeAlpha Python Programming Internship**

An interactive, text-based implementation of the classic Hangman word-guessing game in Python.

---

## 📌 Project Overview

The **Hangman Game** challenges the user to guess a hidden word one letter at a time within a limited number of attempts. For each incorrect letter, a part of the hangman figure is drawn on the gallows. The player wins if they complete the word before exceeding the maximum number of incorrect guesses.

### 🎯 Key Requirements & Scope
- **Predefined Word List:** Uses a curated list of 5 predefined words (`PYTHON`, `DEVELOPER`, `HANGMAN`, `ALGORITHM`, `INTERNSHIP`).
- **Attempts Allowed:** Maximum of 6 incorrect guesses.
- **Console Interface:** Clean, ASCII text-based console output with visual hangman progression.
- **Input Handling:** Robust input validation (single alphabetic character, case-insensitivity, prevents duplicate guess penalties).
- **Game Progression & Replay:** Scoreboard tracking wins across multiple rounds and an option to play again.

---

## 🛠️ Key Concepts Used

| Concept | Usage in Project |
| :--- | :--- |
| `random` | Random selection of words from the predefined list using `random.choice()`. |
| `while` loops | Main game loop running until win/loss condition is satisfied, and the outer replay loop. |
| `if-elif-else` | Input validation, checking if a letter is in the secret word, and game termination checks. |
| `strings` | String formatting, case normalization (`upper()`), masking secret word characters. |
| `lists` & `sets` | Storing the word bank, hangman ASCII stages, and tracking unique guessed letters. |

---

## 📁 Project Structure

```text
Task_1_Hangman_Game/
├── hangman.py          # Main executable Python game script
└── README.md           # Documentation for Task 1
```

---

## 🚀 How to Run

### Prerequisites
- Python 3.8 or higher installed on your system.

### Execution Command
Open your terminal or command prompt, navigate to the project directory, and run:

```bash
python Task_1_Hangman_Game/hangman.py
```
or from within the folder:
```bash
cd Task_1_Hangman_Game
python hangman.py
```

---

## 🎮 Sample Gameplay Walkthrough

```text
============================================================
              WELCOME TO CODEALPHA HANGMAN              
============================================================
Rules:
 1. Guess the secret word one letter at a time.
 2. You have a maximum of 6 incorrect guesses.
 3. Input is case-insensitive.
============================================================

A new secret word has been chosen! Good luck!

       +---+
       |   |
           |
           |
           |
           |
    =========
    
Word: _ _ _ _ _ _
Guessed Letters : None
Remaining Lives : 6/6

Enter a letter to guess: P
[+] Great job! 'P' is in the word.

       +---+
       |   |
           |
           |
           |
           |
    =========
    
Word: P _ _ _ _ _
Guessed Letters : P
Remaining Lives : 6/6

Enter a letter to guess: E
[-] Sorry! 'E' is not in the word.

       +---+
       |   |
       O   |
           |
           |
           |
    =========
    
Word: P _ _ _ _ _
Guessed Letters : E, P
Remaining Lives : 5/6
```

---

## 👨‍💻 Author

- **Prince Raj**
- GitHub: [@Pr1nce-Raj](https://github.com/Pr1nce-Raj)
- Organization: CodeAlpha
