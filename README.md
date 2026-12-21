#  Datheon Python Internship
> A collection of Python projects and practical assignments completed as part of my **Python Internship at Datheon**.
This repository documents my journey through **four hands-on internship tasks**, focusing on Python programming, problem-solving, application development, and writing structured and maintainable code.

---

## 📌 Internship Overview

| 📋 | Details |
|:---|:---|
| 🏢 **Organization** | Datheon |
| 💼 **Program** | Python Internship |
| 📚 **Total Tasks** | 4 |
| 🐍 **Primary Language** | Python |
| 📂 **Repository** | GitHub |

### 📊 Progress

**1 / 4 Tasks Completed**

`█████░░░░░░░░░░░░░░░ 25%`

| # | Task | Status |
|:---:|:---|:---:|
| **01** | 🎮 Hangman Game | ✅ **Completed** |
| **02** | 🔒 To be updated | ⏳ **Upcoming** |
| **03** | 🔒 To be updated | ⏳ **Upcoming** |
| **04** | 🔒 To be updated | ⏳ **Upcoming** |

> 💡 This README will be updated as the remaining internship tasks are completed.

---

# 🚀 Projects

## 01 · 🎮 Hangman Game

**Status:** ✅ Completed  
**Type:** Command-Line Application  
**Language:** 🐍 Python

### 📖 Overview

The first task of the Datheon Python Internship was to develop a **command-line Hangman Game using Python**.

The game challenges the player to identify a hidden word by guessing one character at a time. Correct guesses reveal the corresponding characters, while incorrect guesses progressively build the Hangman figure.

The project uses a separate word bank and a dedicated module for the ASCII-art drawings, keeping the different components of the application organized.

### ✨ Features

- 👤 **Player Personalization** — Takes the player's name as input
- 🔤 **Character-Based Guessing** — Allows the player to guess one character at a time
- 🧩 **Dynamic Word Display** — Reveals correctly guessed characters in their positions
- ❌ **Incorrect Guess Tracking** — Keeps track of unsuccessful guesses
- 🎨 **ASCII Hangman** — Displays progressive Hangman stages
- 📖 **External Word Bank** — Uses `words.txt` to store available words
- 🔄 **Guess Handling** — Processes repeated and invalid guesses
- 🏆 **Win Detection** — Identifies when the player successfully guesses the word
- 💀 **Loss Detection** — Ends the game when the maximum attempts are reached
- 💻 **Terminal-Based Gameplay** — Runs directly from the command line

---

### 🧠 Concepts Applied

This project provided practical experience with:

```text
🐍 Python Fundamentals
│
├── Variables & Data Types
├── Strings & String Manipulation
├── Lists
├── Loops
├── Conditional Statements
├── Functions
├── User Input
├── File Handling
├── ASCII Art
└── Game Logic & Problem Solving
```

---

### 📂 Project Structure

```text
Datheon/
│
├── Hangman/
│   │
│   ├── hangman.py
│   │   ├── Main game logic
│   │   ├── User interaction
│   │   └── Guess processing
│   │
│   ├── drawing.py
│   │   └── ASCII Hangman drawings
│   │
│   ├── words.txt
│   │   └── Word bank
│   │
│   └── ...
│
└── README.md
```

### 📄 File Description

| File | Description |
|:---|:---|
| `hangman.py` | 🎮 Contains the main game logic and user interaction |
| `drawing.py` | 🎨 Contains the ASCII-art Hangman stages |
| `words.txt` | 📖 Contains the collection of words used by the game |

---

## ⚙️ Getting Started

### 📋 Prerequisites

Make sure **Python 3.x** is installed on your system.

Check your Python installation:

```bash
python --version
```

### 📥 Clone the Repository

```bash
git clone <repository-url>
```

### 📁 Navigate to the Project

```bash
cd Datheon/Hangman
```

### ▶️ Run the Application

```bash
python hangman.py
```

---

## 🖥️ Gameplay

A typical game session:

```text
Enter your name: Srishti

Hello Srishti!
Welcome to the Hangman Game.

Word: _ _ _ _ _ _

Enter a character: p

Word: p _ _ _ _ _

Enter a character: y

Word: p y _ _ _ _
```

As incorrect guesses are made, the Hangman drawing progresses until the player either guesses the word or reaches the maximum number of attempts.

---

# 🛠️ Technology Stack

| Technology | Purpose |
|:---|:---|
| 🐍 **Python 3** | Application development |
| 🔧 **Git** | Version control |
| 🐙 **GitHub** | Source code management & project documentation |

---

# 📈 Skills & Learning

Through the internship tasks, I am working on developing practical skills in:

- 🐍 Python programming
- 🧠 Problem-solving and logical thinking
- 🏗️ Application development
- 🧩 Breaking requirements into smaller components
- 🐞 Debugging and testing
- 📁 File handling and project organization
- 📝 Writing readable and maintainable code
- 🔧 Git and GitHub
- 📚 Technical documentation

---

# 🔄 Development Workflow

Each internship task follows a practical development process:

```text
📋 Understand Requirements
          ↓
💡 Plan the Solution
          ↓
💻 Implement
          ↓
🧪 Test & Debug
          ↓
✨ Refine
          ↓
📝 Document
```

This approach helps me focus not only on completing the task, but also on understanding the reasoning and development process behind it.

---

# 🗺️ Internship Roadmap

The repository will gradually grow as the remaining tasks are completed:

```text
Datheon/
│
├── 🎮 Hangman/          ✅ Completed
│
├── 📁 Task-2/           ⏳ Upcoming
│
├── 📁 Task-3/           ⏳ Upcoming
│
├── 📁 Task-4/           ⏳ Upcoming
│
└── 📄 README.md
```

> 🚧 The remaining task names and documentation will be added as the internship progresses.

---

# 👩‍💻 Author

### Srishti Gupta

**Python Intern · Datheon**

Building, learning, and improving one project at a time.

---

⭐ If you find this repository useful, feel free to explore the projects and follow my progress throughout the internship.
