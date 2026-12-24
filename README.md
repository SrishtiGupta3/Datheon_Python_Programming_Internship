# Datheon Python Internship

> A collection of Python projects and practical assignments completed as part of my **Python Internship at Datheon**.  
> This repository documents my journey through **four hands-on internship tasks**, focusing on Python programming, problem-solving, application development, automation, and writing structured and maintainable code.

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

**3 / 4 Tasks Completed**

`███████████████░░░░░ 75%`

| # | Task | Status |
|:---:|:---|:---:|
| **01** | 🎮 Hangman Game | ✅ **Completed** |
| **02** | 📈 Stock Portfolio Performance Tracker | ✅ **Completed** |
| **03** | 📁 Automatic File Organizer | ✅ **Completed** |
| **04** | 🔒 To be updated | ⏳ **Upcoming** |

> 💡 This README will be updated as the remaining internship task is completed.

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

### 🧠 Concepts Applied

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

## 02 · 📈 Stock Portfolio Performance Tracker

**Status:** ✅ Completed  
**Type:** Command-Line Application  
**Language:** 🐍 Python

### 📖 Overview

The second task of the Datheon Python Internship was to develop a **Stock Portfolio Performance Tracker** using Python.

The application allows users to enter their stock holdings, including ticker symbols, quantities, and purchase prices. It then retrieves current stock prices and calculates the performance of individual holdings as well as the overall portfolio.

The project also validates ticker symbols using an external data file and generates a CSV summary of the portfolio.

### ✨ Features

- 📊 **Portfolio Management** — Allows users to enter multiple stock holdings
- 🔎 **Ticker Validation** — Validates ticker symbols using `info.txt`
- 🔢 **Quantity Validation** — Ensures that share quantities are valid positive numbers
- 💰 **Purchase Price Validation** — Validates stock purchase prices
- 📡 **Current Price Retrieval** — Fetches current stock prices using `yfinance`
- 💵 **Invested Amount Calculation** — Calculates the total amount invested in each stock
- 📈 **Current Market Value** — Calculates the current value of each holding
- 🟢 **Profit/Loss Analysis** — Determines whether each holding is in profit, loss, or break-even
- 📊 **Profit/Loss Percentage** — Calculates the percentage performance of each holding
- 📋 **Portfolio Report** — Displays an organized stock-wise portfolio report
- 💼 **Overall Portfolio Analysis** — Calculates total invested amount, current market value, and overall performance
- 📄 **CSV Export** — Automatically generates `portfolio_summary.csv`
- ⚠️ **Input Validation** — Handles invalid ticker, quantity, price, and menu inputs

### 🧠 Concepts Applied

```text
🐍 Python Programming
│
├── Variables & Data Types
├── Lists & Dictionaries
├── Loops
├── Conditional Statements
├── Exception Handling
├── User Input Validation
├── File Handling
├── CSV Processing
├── External Libraries
├── Data Formatting
└── Financial Calculations
```

### 🛠️ Library Used

| Library | Purpose |
|:---|:---|
| `csv` | Reading ticker information and generating portfolio summary |
| `yfinance` | Retrieving current stock market prices |

Install the required external library using:

```bash
pip install yfinance
```

### 📂 Project Structure

```text
Datheon/
│
├── Stock_Portfolio_Tracker/
│   │
│   ├── portfolio_tracker.py
│   │   └── Main portfolio tracker program
│   │
│   ├── info.txt
│   │   └── Valid ticker information
│   │
│   └── portfolio_summary.csv
│       └── Generated portfolio summary
│
└── README.md
```

> ℹ️ `portfolio_summary.csv` is generated automatically when the program is executed.

### 📄 File Description

| File | Description |
|:---|:---|
| `portfolio_tracker.py` | 📈 Contains the main portfolio tracking logic |
| `info.txt` | 🔎 Contains the ticker information used for validation |
| `portfolio_summary.csv` | 📊 Automatically generated CSV containing portfolio details |

---

## 03 · 📁 Automatic File Organizer

**Status:** ✅ Completed  
**Type:** Desktop File Automation Utility  
**Language:** 🐍 Python

### 📖 Overview

The third task of the Datheon Python Internship was to build an **Automatic File Organizer** that helps organize cluttered directories by automatically sorting files into category-based folders according to their file extensions.

The utility takes a directory path from the user, scans the files inside it, identifies their extensions, dynamically creates appropriate category folders, and safely moves the files into their corresponding locations.

The program also handles duplicate filenames, unsupported file types, permission issues, and other unexpected errors while providing a formatted execution summary.

### ✨ Features

- 📂 **User-Provided Directory** — Accepts a directory path from the user
- ✅ **Path Validation** — Verifies that the provided path exists and is a directory
- 🔍 **File Scanning** — Uses `os.scandir()` to inspect directory contents
- 🏷️ **Extension Detection** — Identifies file extensions using `os.path.splitext()`
- 🗂️ **Automatic Categorization** — Maps file extensions to appropriate folders
- 📁 **Dynamic Folder Creation** — Creates category folders when required
- 🔄 **Duplicate Handling** — Renames conflicting files using `_1`, `_2`, etc.
- 🚚 **Safe File Movement** — Uses `shutil.move()` to relocate files
- ⚠️ **Exception Handling** — Handles permission, file, and unexpected errors
- ⏭️ **Unsupported File Handling** — Skips files whose extensions are not mapped
- 📊 **Execution Summary** — Displays scanned, relocated, skipped, and error counts
- 🔤 **Case-Insensitive Extensions** — Handles extensions such as `.JPG` and `.jpg`

### 🗂️ Supported Categories

| Category | Example Extensions |
|:---|:---|
| 💻 **Code** | `.py`, `.c`, `.java`, `.cpp`, `.js` |
| 🎵 **Audio** | `.mp3`, `.wav`, `.aac` |
| 📄 **Documents** | `.pdf`, `.docx`, `.txt` |
| 🖼️ **Images** | `.jpg`, `.jpeg`, `.png`, `.gif` |
| 🎬 **Videos** | `.mp4`, `.mkv`, `.avi` |
| 📦 **Archives** | `.zip`, `.rar`, `.7z` |

### 🧠 Concepts Applied

```text
🐍 Python Programming
│
├── os Module
├── shutil Module
├── File & Directory Handling
├── os.scandir()
├── os.path.splitext()
├── os.path.join()
├── Dictionaries
├── Loops
├── Conditional Statements
├── Exception Handling
├── Path Validation
├── File Collision Handling
└── Automation & Problem Solving
```

### 📂 Project Structure

```text
Datheon/
│
├── Automatic_File_Organizer/
│   │
│   └── organizer.py
│       └── Main file organization utility
│
└── README.md
```

### 📄 File Description

| File | Description |
|:---|:---|
| `organizer.py` | 📁 Contains the complete automatic file organization logic |

### ▶️ Example Workflow

```text
User enters directory path
          ↓
Validate directory
          ↓
Scan files using os.scandir()
          ↓
Identify file extension
          ↓
Find corresponding category
          ↓
Create category folder if required
          ↓
Check for filename collision
          ↓
Move file safely
          ↓
Display execution summary
```

---

## 04 · 🔒 Upcoming Task

**Status:** ⏳ Upcoming

The fourth internship task will be added to this repository along with its implementation, documentation, features, and concepts learned.

---

# ⚙️ Getting Started

## 📋 Prerequisites

Make sure **Python 3.x** is installed on your system.

Check your Python installation:

```bash
python --version
```

## 📥 Clone the Repository

```bash
git clone <repository-url>
```

## 📁 Navigate to the Projects

For the Hangman Game:

```bash
cd Datheon/Hangman
```

For the Stock Portfolio Tracker:

```bash
cd Datheon/Stock_Portfolio_Tracker
```

For the Automatic File Organizer:

```bash
cd Datheon/Automatic_File_Organizer
```

## ▶️ Run the Applications

**Hangman:**

```bash
python hangman.py
```

**Stock Portfolio Tracker:**

```bash
python portfolio_tracker.py
```

**Automatic File Organizer:**

```bash
python organizer.py
```

---

# 🛠️ Technology Stack

| Technology | Purpose |
|:---|:---|
| 🐍 **Python 3** | Application development |
| 🔧 **Git** | Version control |
| 🐙 **GitHub** | Source code management & project documentation |
| 📊 **CSV** | Data storage and portfolio reporting |
| 📈 **yfinance** | Current stock price retrieval |
| 📁 **os / shutil** | File and directory automation |

---

# 📈 Skills & Learning

Through the internship tasks, I am working on developing practical skills in:

- 🐍 Python programming
- 🧠 Problem-solving and logical thinking
- 🏗️ Application development
- 🤖 Automation
- 🧩 Breaking requirements into smaller components
- 🐞 Debugging and testing
- 📁 File and directory handling
- 📊 Working with structured data
- 🔌 Using external Python libraries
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

The repository will gradually grow as the remaining task is completed:

```text
Datheon/
│
├── 🎮 Hangman/                       ✅ Completed
│
├── 📈 Stock_Portfolio_Tracker/      ✅ Completed
│
├── 📁 Automatic_File_Organizer/     ✅ Completed
│
├── 📁 Task-4/                        ⏳ Upcoming
│
└── 📄 README.md
```

> 🚧 The fourth task will be documented here once the internship progresses.

---

# 👩‍💻 Author

### Srishti Gupta

**Python Intern · Datheon**

Building, learning, and improving one project at a time.

---

⭐ If you find this repository useful, feel free to explore the projects and follow my progress throughout the internship.
