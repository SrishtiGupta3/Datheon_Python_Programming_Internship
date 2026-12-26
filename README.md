# Datheon Python Internship

> A collection of Python projects and practical assignments completed as part of my **Python Internship at Datheon**.
> This repository documents my journey through **four hands-on internship tasks**, focusing on Python programming, problem-solving, application development, automation, and writing structured and maintainable code.

---

## 📌 Internship Overview

| **📋**                  | **Details**       |
| ----------------------- | ----------------- |
| 🏢 **Organization**     | Datheon           |
| 💼 **Program**          | Python Internship |
| 📚 **Total Tasks**      | 4                 |
| 🐍 **Primary Language** | Python            |
| 📂 **Repository**       | GitHub            |

### 📊 Progress

**4 / 4 Tasks Completed**

`████████████████████ 100%`

| **#**  | **Task**                               | **Status**      |
| ------ | -------------------------------------- | --------------- |
| **01** | 🎮 Hangman Game                        | ✅ **Completed** |
| **02** | 📈 Stock Portfolio Performance Tracker | ✅ **Completed** |
| **03** | 📁 Automatic File Organizer            | ✅ **Completed** |
| **04** | 🤖 Rule-Based Customer Support Chatbot | ✅ **Completed** |

> 💡 All four internship tasks have been completed and documented in this repository.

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

| **File**     | **Description**                                      |
| ------------ | ---------------------------------------------------- |
| `hangman.py` | 🎮 Contains the main game logic and user interaction |
| `drawing.py` | 🎨 Contains the ASCII-art Hangman stages             |
| `words.txt`  | 📖 Contains the collection of words used by the game |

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

| **Library** | **Purpose**                                                 |
| ----------- | ----------------------------------------------------------- |
| `csv`       | Reading ticker information and generating portfolio summary |
| `yfinance`  | Retrieving current stock market prices                      |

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

| **File**                | **Description**                                             |
| ----------------------- | ----------------------------------------------------------- |
| `portfolio_tracker.py`  | 📈 Contains the main portfolio tracking logic               |
| `info.txt`              | 🔎 Contains the ticker information used for validation      |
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

| **Category**     | **Example Extensions**              |
| ---------------- | ----------------------------------- |
| 💻 **Code**      | `.py`, `.c`, `.java`, `.cpp`, `.js` |
| 🎵 **Audio**     | `.mp3`, `.wav`, `.aac`              |
| 📄 **Documents** | `.pdf`, `.docx`, `.txt`             |
| 🖼️ **Images**   | `.jpg`, `.jpeg`, `.png`, `.gif`     |
| 🎬 **Videos**    | `.mp4`, `.mkv`, `.avi`              |
| 📦 **Archives**  | `.zip`, `.rar`, `.7z`               |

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

| **File**       | **Description**                                            |
| -------------- | ---------------------------------------------------------- |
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

## 04 · 🤖 Rule-Based Customer Support Chatbot

**Status:** ✅ Completed
**Type:** Command-Line Application
**Language:** 🐍 Python

### 📖 Overview

The fourth task of the Datheon Python Internship was to develop a **rule-based customer support chatbot using Python**.

The chatbot processes user queries using **regular expressions (Regex)** and predefined intent-matching rules. It retrieves relevant responses from a **JSON-based FAQ dataset** and provides contextual responses for supported queries.

The application also supports greeting and exit handling, input normalization, empty-input handling, multi-intent matching, and graceful fallback responses for unrecognized queries.

### ✨ Features

- 💬 **Interactive Conversation** — Continuously accepts and processes user queries
- 🔍 **Regex-Based Intent Detection** — Uses regular expressions to identify predefined user intents
- 📚 **JSON-Based FAQ Dataset** — Stores greetings and FAQ responses separately from chatbot logic
- 🎯 **Context-Aware Matching** — Uses intent-specific patterns to reduce incorrect keyword matches
- 🔀 **Multi-Intent Matching** — Handles multiple supported intents within a single query
- 👋 **Greeting Support** — Recognizes common greetings such as `hello`, `hi`, `hey`, and `good morning`
- 🙏 **Thank-You Handling** — Responds to common appreciation messages
- 🚪 **Clean Exit Handling** — Supports `bye`, `exit`, and `quit`
- ⚠️ **Fallback Handling** — Provides a helpful response for unsupported queries
- 🛡️ **Empty Input Handling** — Handles blank user input without terminating the program
- 🔡 **Input Normalization** — Uses `strip()` and `lower()` to standardize user input

### 🧠 Concepts Applied

```text
🐍 Python Programming
│
├── JSON File Handling
├── Regular Expressions (Regex)
├── Pattern Matching
├── String Normalization
├── Dictionaries & Lists
├── Loops
├── Conditional Statements
├── Boolean State Tracking
├── User Input Handling
├── Multi-Intent Processing
├── Fallback Handling
└── Rule-Based Conversational Logic
```

### 🛠️ Libraries Used

| **Library** | **Purpose**                               |
| ----------- | ----------------------------------------- |
| `json`      | Reading and processing the FAQ dataset    |
| `re`        | Regular expression-based pattern matching |

### 📂 Project Structure

```text
Datheon/
│
├── Task-4/
│   │
│   ├── chatbot.py
│   │   └── Main chatbot logic
│   │
│   └── sample_faq.json
│       └── Greetings and FAQ responses
│
└── README.md
```

### 📄 File Description

| **File**          | **Description**                                                                                              |
| ----------------- | ------------------------------------------------------------------------------------------------------------ |
| `chatbot.py`      | 🤖 Contains the chatbot logic, input processing, intent detection, response handling, and fallback mechanism |
| `sample_faq.json` | 📚 Contains predefined greetings, FAQ questions, and corresponding answers                                   |

### 🔄 Chatbot Workflow

```text
User enters query
        ↓
Normalize input
(strip + lower)
        ↓
Check empty input
        ↓
Check exit command
        ↓
Check greeting
        ↓
Match predefined intents using Regex
        ↓
Identify matching intent(s)
        ↓
Retrieve corresponding response
        ↓
Display response
        ↓
No intent matched?
        ↓
Fallback response
```

### 💬 Example Interaction

```text
================================================================================
                         CUSTOMER SUPPORT CHATBOT
================================================================================

Bot: Hello! How can I help you?

You: What are your operating hours?
Bot: We operate Monday through Friday from 9:00 AM to 6:00 PM IST.

You: How do I submit my internship project?
Bot: You can submit your public GitHub repository link through your Student Workspace.

You: When will I receive my certificate?
Bot: Certificates are reviewed and issued within 3-5 business days after your code review.

You: Thanks!
Bot: Happy to help!

You: bye
Bot: Bye! Hope you have a wonderful day!
```

### 🔀 Multi-Intent Matching

The chatbot can identify multiple supported intents within a single user query.

For example:

```text
You: What are your hours and how do I submit my project?
```

The chatbot identifies both:

1. Business Hours
2. Project Submission

and provides the corresponding responses.

### ⚠️ Fallback Handling

If the user's query does not match any predefined intent, the chatbot provides a graceful fallback instead of terminating.

```text
You: What is the weather today?

Bot: Sorry, I don't understand your query.
Bot: I can help with business hours,
Bot: project submission, certificates, and related FAQs.
```

### 🧪 Testing

| **Test Case**                         | **Expected Behavior**                             |
| ------------------------------------- | ------------------------------------------------- |
| `hello`                               | Greeting response                                 |
| `What are your hours?`                | Business-hours response                           |
| `When do you operate?`                | Business-hours response                           |
| `How do I submit my project?`         | Project-submission response                       |
| `How can I get an internship?`        | Should not incorrectly trigger project submission |
| `When will I receive my certificate?` | Certificate response                              |
| `Thanks!`                             | Thank-you response                                |
| Unsupported query                     | Fallback response                                 |
| Empty input                           | Prompt for valid input                            |
| `bye`                                 | Exit chatbot                                      |

### 🎯 Learning Outcome

Through this task, I gained practical experience in developing a **rule-based conversational application** using Python.

The project strengthened my understanding of **regular expressions, JSON data handling, input normalization, intent detection, multi-intent processing, and fallback mechanisms**.

It also helped me understand the importance of designing **specific and context-aware matching rules** instead of relying only on individual keywords.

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

For the Rule-Based Customer Support Chatbot:

```bash
cd Datheon/Rule-Based-Chatbot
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

**Rule-Based Customer Support Chatbot:**

```bash
python chatbot.py
```

> ℹ️ The chatbot requires `sample_faq.json` to be present in the same project directory as `chatbot.py`.

---

# 🛠️ Technology Stack

| **Technology**      | **Purpose**                                    |
| ------------------- | ---------------------------------------------- |
| 🐍 **Python 3**     | Application development                        |
| 🔧 **Git**          | Version control                                |
| 🐙 **GitHub**       | Source code management & project documentation |
| 📊 **CSV**          | Data storage and portfolio reporting           |
| 📈 **yfinance**     | Current stock price retrieval                  |
| 📄 **JSON**         | FAQ and structured data storage                |
| 🔎 **Regex (`re`)** | Pattern matching and intent detection          |
| 📁 **os / shutil**  | File and directory automation                  |

---

# 📈 Skills & Learning

Through the internship tasks, I am working on developing practical skills in:

- 🐍 Python programming
- 🧠 Problem-solving and logical thinking
- 🏗️ Application development
- 🤖 Automation
- 🧩 Breaking requirements into smaller components
- 🔍 Regular expression and pattern matching
- 💬 Rule-based conversational logic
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

All four internship tasks have now been completed:

```text
Datheon/
│
├── 🎮 Hangman/                       ✅ Completed
│
├── 📈 Stock_Portfolio_Tracker/      ✅ Completed
│
├── 📁 Automatic_File_Organizer/     ✅ Completed
│
├── 🤖 Rule-Based-ChatBot/            ✅ Completed
│
└── 📄 README.md
```

> 🎉 All four tasks of the Datheon Python Internship have been completed and documented.

---

# 👩‍💻 Author

### Srishti Gupta

**Python Intern · Datheon**

Building, learning, and improving one project at a time.

---

⭐ If you find this repository useful, feel free to explore the projects and follow my progress throughout the internship.
