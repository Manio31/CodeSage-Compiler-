# CodeSage — Intelligent Code Analyzer & Mini Compiler

CodeSage is a Python-based mini compiler designed to analyze and process a simplified C-like programming language. It performs lexical analysis, syntax analysis using LL(1) parsing, semantic analysis, symbol table management, and intermediate code generation.

The project provides a graphical user interface (GUI) built with Tkinter, allowing users to write source code and view compiler analysis results in an organized environment.

## 1. Project Overview

CodeSage demonstrates the fundamental phases of compiler construction. It analyzes source code, identifies lexical, syntax, and semantic errors, and generates Three-Address Code (TAC) for valid programs.

## 2. Project Objectives

- Understand the fundamental phases of compiler construction.
- Implement a lexical analyzer for token generation.
- Implement an LL(1) parser for syntax analysis.
- Calculate FIRST and FOLLOW sets.
- Generate an LL(1) parsing table.
- Detect and report multiple syntax errors.
- Perform basic semantic analysis and type checking.
- Manage identifiers through a symbol table.
- Generate intermediate code using Three-Address Code.
- Provide a user-friendly graphical interface.

## 3. Features and Functionalities

### Lexical Analysis
- Identifies keywords, identifiers, operators, numbers, and symbols.
- Generates tokens from source code.
- Detects invalid characters.

### Syntax Analysis
- Uses LL(1) parsing.
- Calculates FIRST and FOLLOW sets.
- Generates an LL(1) parsing table.
- Detects syntax errors.
- Supports basic syntax error recovery.

### Semantic Analysis
- Detects undeclared variables.
- Identifies duplicate variable declarations.
- Performs basic type checking.

### Symbol Table
- Stores declared variables.
- Maintains variable names and data types.
- Displays symbol information through the GUI.

### Intermediate Code Generation
- Generates Three-Address Code (TAC).
- Uses temporary variables.
- Supports arithmetic expressions.
- Handles operator precedence and parentheses.

### Graphical User Interface
- Source code editor.
- Token table.
- Compiler output console.
- Symbol table display.
- Error detection panel.
- Intermediate code display.

## 4. Technologies Used

- **Programming Language:** Python
- **GUI Framework:** Tkinter
- **Compiler Technique:** LL(1) Parsing
- **Data Structure:** Lists and Dictionaries
- **Development Environment:** Visual Studio Code

## 5. Project Folder Structure

```text
CodeSage Project/
│
├── src/
│   ├── __init__.py
│   ├── lexer.py
│   ├── parser.py
│   ├── semantic.py
│   ├── symbol_table.py
│   └── intermediate_code.py
│
├── gui/
│   └── main_window.py
│
├── tests/
│
├── examples/
│
├── main.py
├── requirements.txt
└── README.md
```

## 6. Installation and Execution

### Prerequisites

- Python 3.x
- Visual Studio Code (recommended)

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Open the Project Directory

```bash
cd CodeSage-Project
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the Application

```bash
python main.py
```

## 7. Sample Input

```c
int main() {
    int x = 10;
    int y = 20;
    int sum = x + y;
    return sum;
}
```

## 8. Expected Intermediate Code

```text
t1 = x + y
sum = t1
```

## 9. Error Detection Examples

CodeSage can identify:

- Invalid lexical characters.
- Missing semicolons.
- Invalid expressions.
- Undeclared variables.
- Duplicate variable declarations.
- Basic type mismatches.

## 10. Project Limitations

- Supports a simplified C-like programming language.
- Does not support the complete C programming language.
- Does not include Abstract Syntax Tree (AST) generation.
- Intermediate code generation supports basic arithmetic assignments.
- Advanced compiler optimizations and machine code generation are not implemented.

## 11. Future Improvements

- Expand programming language grammar.
- Improve syntax error recovery.
- Extend semantic analysis.
- Support additional intermediate code instructions.
- Add more compiler testing features.

## 12. Project Information

**Project Name:** CodeSage — Intelligent Code Analyzer & Mini Compiler

**Project Type:** Compiler Construction Project

**Programming Language:** Python

**Interface:** Tkinter GUI

---

*Developed as an academic project to demonstrate the fundamental concepts and phases of compiler construction.*