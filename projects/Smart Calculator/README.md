
# 🧮 Smart Calculator

A feature-rich, menu-driven calculator built using Python. It goes beyond basic arithmetic by providing advanced mathematical operations, number analysis, calculation history, and a smart `ANS` feature that allows users to reuse their previous numerical results.

**Author:** Saptarshi Mondal

---

## 📌 Overview

Smart Calculator is a Python-based console application designed to perform basic and advanced mathematical calculations through an interactive menu.

The application includes input validation, reusable functions, error handling for common mathematical operations, and calculation history management.

It is also a practical project for understanding Python programming concepts such as functions, loops, conditional statements, dictionaries, lists, and modules.

## ✨ Features

### 1. Basic Mathematical Operations
- Addition
- Subtraction
- Multiplication
- Division
- Modulus
- Power
- Floor Division

### 2. Advanced Mathematical Operations
- Square of a number
- Cube of a number
- Square root
- Factorial
- Percentage calculation
- Absolute value

### 3. Number Analysis
- Prime number checker
- Even or odd checker
- Find maximum and minimum numbers
- Calculate average of multiple numbers

### 4. Smart Calculator Utilities
- **Calculation History:** View previous calculations with timestamps.
- **Clear History:** Clear the current calculation history.
- **ANS Feature:** Reuse the previous numerical result in subsequent calculations.
- **Input Validation:** Handles invalid numerical inputs.
- **Error Handling:** Prevents common mathematical errors, such as division by zero.
- **Interactive Menu:** Easy-to-use menu-driven interface.

## 🛠️ Technologies Used

- **Programming Language:** Python 3
- **Modules:**
  - `datetime` – To record calculation timestamps.
  - `math` – For mathematical operations such as square root, factorial, and integer square root.

## 📂 Project Structure

```text
Smart-Calculator-Pro/
│
├── smart_calculator.py
└── README.md
```

## ⚙️ Installation & Setup

### Prerequisites

- Python 3.8 or above
- Any code editor (VS Code, PyCharm, etc.)

### Step 1: Clone the Repository

```bash
git clone https://github.com/your-username/Smart-Calculator-Pro.git
```

### Step 2: Navigate to the Project Directory

```bash
cd Smart-Calculator-Pro
```

### Step 3: Run the Application

```bash
python smart_calculator.py
```

No external Python packages are required.

## 💻 Application Menu

```text
==========================================
             SMART CALCULATOR
==========================================

BASIC OPERATIONS
1. Addition
2. Subtraction
3. Multiplication
4. Division
5. Modulus
6. Power
7. Floor Division

ADVANCED OPERATIONS
8. Square
9. Cube
10. Square Root
11. Factorial
12. Percentage
13. Absolute Value

NUMBER ANALYSIS
14. Check Prime Number
15. Check Even or Odd
16. Maximum and Minimum
17. Calculate Average

CALCULATOR UTILITIES
18. View History
19. Clear History
20. Show Last Answer (ANS)

0. Exit
==========================================
```

## 🚀 Usage Examples

### Example 1: Addition

```text
Enter your choice: 1
Enter first number: 25
Enter second number: 15

Result: 40.0
```

### Example 2: Square Root

```text
Enter your choice: 10
Enter a number: 144

Result: 12.0
```

### Example 3: Percentage

```text
Enter your choice: 12
Enter percentage: 20
Enter total value: 500

Result: 100.0
```

### Example 4: Using ANS

```text
Enter your choice: 1
Enter first number: 100
Enter second number: 50

Result: 150.0

Enter your choice: 2
Enter first number: ANS
Enter second number: 25

Result: 125.0
```

## 📚 Python Concepts Implemented

This project demonstrates the practical implementation of:

- Variables and data types
- Arithmetic and logical operators
- Conditional statements (`if`, `elif`, `else`)
- Loops (`while`, `for`)
- Functions and return values
- Function parameters and arguments
- Lists and dictionaries
- Global variables
- Input validation
- Exception handling (`try-except`)
- Python modules and built-in functions
- Mathematical problem-solving

## 🔮 Future Enhancements

The following features can be considered for future versions:

- Scientific calculator with trigonometric functions.
- Permanent calculation history using file handling.
- Export calculation history to CSV.
- Financial calculator (EMI, GST, interest, discounts).
- Memory operations (M+, M-, MR, MC).
- Expression-based calculations.
- GUI-based calculator using Tkinter.
- Dark and light themes.

## 👨‍💻 Author

**Saptarshi Mondal**

- GitHub: [@sevenrishi](https://github.com/sevenrishi)
- LinkedIn: [Saptarshi Mondal](https://linkedin.com/in/sevenrishi)

---

⭐ If you find this project useful, consider giving it a star!
