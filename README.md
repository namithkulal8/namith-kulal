🖥️ MCPP Python Programming Assignment

👨‍🎓 Student Details
————————————————————————————
Name	Namith kulal
USN	MT26AI030
Section	F
Subject	Modern Computing and Python Programming

—————————————————————————————————-
 
📚 Assignment Overview,

This repository contains three Python programming assignments designed to demonstrate fundamental Python concepts, including functions, loops, conditional statements, arithmetic operations, and modules.
—————————————————————————————————-———————
📌 List of Programs,

1. 🧮 Simple Calculator – calculator.py
2. 🔢 Nested Loop Program – patterns.py
3. 📦 Python Module Program – mymath.py and main.py

—————————————————————————————————-———————
 
🧮 Q1. Simple Calculator (calculator.py)

🎯 Aim,
To develop a menu-driven Python calculator that performs basic arithmetic operations using separate user-defined functions.

📝 Explanation,
This program implements a simple calculator with five menu options: Addition, Subtraction, Multiplication, Division, and Exit.
The user selects an operation by entering the corresponding number. The program then accepts two numerical inputs and performs the selected calculation.
Separate functions are defined for each arithmetic operation:
* add() – Performs addition of two numbers.
* subtract() – Performs subtraction of two numbers.
* multiply() – Performs multiplication of two numbers.
* divide() – Performs division of two numbers.
A while loop continuously displays the menu until the user selects the Exit option. The program also handles division by zero by displaying an appropriate error message.

💡 Concepts Used
* User-defined functions
* User input and output
* Conditional statements (if, elif, and else)
* while loop
* Arithmetic operators
* Division-by-zero handling
  
✅ Conclusion
Thus, the simple calculator program was successfully developed and executed using Python functions, conditional statements, and a menu-driven approach.

—————————————————————————————————-———————
 
🔢 Q2. Nested Loop Program (patterns.py)

🎯 Aim
To develop a Python program using nested loops to display multiplication tables from 1 to 10 in a structured grid format.

📝 Explanation
A nested loop is a loop placed inside another loop. It allows repetitive operations to be performed efficiently.
In this program, the outer for loop iterates from 1 to 10, while the inner for loop also iterates from 1 to 10. Both loops work together to calculate and display multiplication values in a grid format.
The multiplication operator (*) is used to calculate the products of the loop variables.
The print() statement with the end="" parameter displays values on the same line. An additional print() statement moves the output to the next line after each row is completed.

💡 Concepts Used
* Nested loops
* for loop
* range() function
* Multiplication operator (*)
* print() function
* end="" parameter for formatted output
  
✅ Conclusion
Thus, the nested-loop program was successfully developed and executed to display multiplication tables from 1 to 10 in a neat and organized grid format.
 
—————————————————————————————————-———————
 
📦 Q3. Python Module Program (mymath.py and main.py)

🎯 Aim
To create a Python module containing user-defined functions and access those functions from another Python program using the import statement.

📝 Explanation
This program demonstrates the concept of Python modules using two separate files: mymath.py and main.py.

1️⃣ 
mymath.py
– Module File
The mymath.py file contains three reusable functions:
* factorial(n) – Calculates the factorial of a given number.
* is_prime(n) – Checks whether a given number is prime.
* reverse_number(n) – Reverses the digits of a given number.
These functions are organized into a single module so they can be imported and reused in other Python programs.

2️⃣ 
main.py
– Main Program
The main.py file imports the module using the following statement:
import mymath
The program displays a menu that allows the user to select an operation. Based on the selected option, the corresponding function from the mymath module is executed.
Available Operations:
* Choice 1: Calculates the factorial of a number.
* Choice 2: Checks whether a number is prime.
* Choice 3: Reverses the digits of a number.
* Choice 4: Exits the program.
  
💡 Concepts Used
* Python modules
* User-defined functions
* import statement
* Code reusability
* User input and output
* Conditional statements
* Modular programming
  
✅ Conclusion
Thus, the Python module program was successfully developed and executed using two separate files, mymath.py and main.py. It demonstrates how functions can be organized into modules and reused in other Python programs through the import statement.
 
—————————————————————————————————-———————
 
🏁 Overall Conclusion
All three Python programming assignments were successfully developed and completed. These programs provided practical experience with fundamental Python programming concepts, including functions, arithmetic operations, loops, nested loops, conditional statements, modules, and code reusability.
Through these exercises, the basic principles of structured and modular programming were understood and implemented effectively.

—————————————————————————————————-———————
 
📂 Repository Structure,
The repository contains the following files:
File Name	Description
calculator.py	🧮 Performs basic arithmetic operations using a menu-driven calculator.
patterns.py	🔢 Displays prime numbers from 2 to 100 using nested loops.
mymath.py	📦 Contains reusable mathematical functions.
main.py	🚀 Imports and executes functions from the mymath module.
README.md	📖 Contains student and assignment details, program explanations, and documentation.
