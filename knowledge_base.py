"""Editable question-answer knowledge base for the Python chatbot."""

QA_PAIRS = [
    {
        "question": "What is Python?",
        "answer": "Python is a high-level, interpreted, general-purpose programming language known for readable syntax."
    },
    {
        "question": "What are Python variables?",
        "answer": "Variables are names that refer to values. Example: age = 20. Python infers the type at runtime."
    },
    {
        "question": "What are Python data types?",
        "answer": "Common built-in types include int, float, str, bool, list, tuple, set, dict and NoneType."
    },
    {
        "question": "What is the difference between a list and a tuple?",
        "answer": "A list is mutable (you can change it) and uses square brackets []. A tuple is immutable and usually uses parentheses ()."
    },
    {
        "question": "What is a dictionary in Python?",
        "answer": "A dictionary stores key-value pairs. Example: student = {'name': 'Asha', 'age': 20}. Access a value with student['name']."
    },
    {
        "question": "What is a set in Python?",
        "answer": "A set is an unordered collection of unique elements. Example: nums = {1, 2, 3}."
    },
    {
        "question": "What is a loop?",
        "answer": "A loop repeats a block of code. Python provides for loops (iterate over items) and while loops (repeat while a condition is true)."
    },
    {
        "question": "What is the difference between for and while loop?",
        "answer": "Use for when iterating over a sequence or known collection. Use while when repetition should continue as long as a condition remains true."
    },
    {
        "question": "What is a function?",
        "answer": "A function is a reusable block of code defined with def. Example: def greet(name): return 'Hello ' + name."
    },
    {
        "question": "What is a lambda function?",
        "answer": "A lambda is a small anonymous function written as a single expression. Example: square = lambda x: x * x."
    },
    {
        "question": "What is OOP?",
        "answer": "Object-oriented programming organizes code around classes and objects. Its common ideas include encapsulation, inheritance, polymorphism and abstraction."
    },
    {
        "question": "What is a class and object?",
        "answer": "A class is a blueprint; an object is an instance created from that class. Example: class Dog: pass; pet = Dog()."
    },
    {
        "question": "What is inheritance?",
        "answer": "Inheritance lets a child class reuse or extend attributes and methods from a parent class."
    },
    {
        "question": "What is exception handling?",
        "answer": "Exception handling manages runtime errors using try and except. You can use else for success and finally for cleanup."
    },
    {
        "question": "What is the difference between break and continue?",
        "answer": "break exits the nearest loop completely. continue skips the rest of the current iteration and moves to the next one."
    },
    {
        "question": "What is list comprehension?",
        "answer": "List comprehension creates a list concisely. Example: squares = [x*x for x in range(5)]."
    },
    {
        "question": "What is a module?",
        "answer": "A module is a Python file containing reusable code. Import it with import module_name."
    },
    {
        "question": "What is pip?",
        "answer": "pip is Python's package installer. For example, pip install numpy installs the NumPy package."
    },
    {
        "question": "What is PEP 8?",
        "answer": "PEP 8 is the widely used style guide for writing readable and consistent Python code."
    },
    {
        "question": "How do you take input in Python?",
        "answer": "Use input(). It returns text, so convert it when needed: age = int(input('Enter age: '))."
    },
    {
        "question": "How do you read a file in Python?",
        "answer": "Use a context manager: with open('notes.txt', 'r', encoding='utf-8') as file: data = file.read(). This closes the file automatically."
    },
    {
        "question": "What is NumPy?",
        "answer": "NumPy is a Python library for efficient numerical computing, especially arrays and mathematical operations."
    },
    {
        "question": "What is Pandas?",
        "answer": "Pandas is a data-analysis library that provides Series and DataFrame structures for working with tabular data."
    },
    {
        "question": "What is the difference between == and is?",
        "answer": "== compares values for equality. is checks whether two references point to the same object."
    },
    {
        "question": "What is None in Python?",
        "answer": "None is Python's special value representing the absence of a value. Compare it using is None."
    },
]
