Multi-Utility Command Line Application

### How to Run the Code

1. Install Python version 3.8 or above on your system.
2. Download and extract the project folder.
3. Open a terminal or command prompt inside the project directory.
4. Run the following command:


python3 main.py

5. Follow the Command Line Menu displayed on the screen to use any of the six utilities.
6. Necessary data files will be automatically generated inside the **data** folder when running relevant operations.


 Description on the Logic Implemented

This project is designed as a unified command-line application that integrates six different utilities into a single Python script. Each module solves a unique computational task using logic appropriate to the problem domain. The intention behind this project is to demonstrate a combination of algorithm implementation, file handling, input validation and text processing techniques in Python.

1. Word Frequency Counter

The word frequency module reads a paragraph or sentence as input from the user and extracts individual words by removing punctuation and converting all letters to lowercase. A dictionary structure is used to count occurrences of each word. This ensures constant-time updates while iterating through the list. Once the counting is completed, results are sorted primarily based on the frequency of words in descending order, and alphabetically for those with equal frequencies. The final output clearly shows which words appear more often in the given input text. This logic is widely used in search engines and content analysis systems.

2. Balanced Brackets Validator

This module verifies whether the arrangement of brackets in a string is properly nested. It supports three types of brackets: parentheses, square brackets and curly braces. A stack data structure is utilized to push every opening bracket encountered. When a closing bracket is seen, the algorithm checks whether it corresponds to the last opening bracket stored in the stack. Any mismatch or early closure results in invalid expression detection. When the entire string finishes scanning, a fully empty stack confirms that the brackets were correctly balanced. This method is commonly applied in compilers and mathematical expression parsing.


 3. Library Management System

This module allows maintaining a simple book database that persists between executions. A JSON file is used for storage and updated dynamically whenever books are added, borrowed or returned. Each book contains attributes such as a unique ID, title, author name, number of total copies and number of borrowed copies. The ID is generated deterministically using a hashing method applied to the combination of title and author. Search functionality enables filtering by title, author or ID. Borrowing and returning operations are implemented with safety checks to prevent invalid operations such as borrowing unavailable copies or returning books not yet borrowed. This demonstrates practical CRUD (Create-Read-Update-Delete) operations in a file-based storage system.



 4. Longest Increasing Subsequence (LIS)

The LIS module calculates the maximum number of elements in a sequence that can be arranged in strictly increasing order while maintaining their original index positions. The algorithm processes each number in the list and determines the correct position for it inside a maintained sequence using binary search. If the number is greater than all existing elements in this sequence, it is appended. Otherwise, the first element greater than or equal to the current number is replaced. This approach allows achieving a time complexity of O(n log n). The final length of the sequence represents the LIS result. This logic has applications in data structure optimization and advanced sequence analysis.


5. URL Shortener

The URL shortener generates a compact six-character code for any long URL entered by the user. It uses random selection of characters from alphanumeric values and ensures uniqueness by validating against an existing JSON database. Every newly created mapping is saved and can be retrieved later using the short code. If the user provides a code instead of a URL, the program returns the original stored link. Although simplified compared to commercial services, this module covers fundamental concepts of hash-based key mapping and collision prevention.



 6. Calculator with History

The calculator supports basic arithmetic operations such as addition, subtraction, multiplication and division. It validates user input to ensure only mathematical characters are allowed before computing the result. Every successful computation is added to a stored history file so users can access past calculations during later sessions. This feature reinforces the concept of safe expression evaluation and persistent data storage.

Conclusion

This project combines multiple computational tasks into one efficient Python-based command-line tool. It effectively demonstrates core programming principles such as dictionary-based counting, stack-based validation, CRUD handling using JSON files, optimization algorithms like LIS, random code generation for URL management and secure evaluation of arithmetic expressions. Each module is independently functional while existing under a single interface for ease of accessibility. Through this assignment, I strengthened knowledge in modular programming, persistent data handling, algorithm implementation and command-line user experience design.


