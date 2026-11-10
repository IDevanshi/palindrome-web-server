# Implementation Details:
The project consists of a Web server implemented using Python sockets and threading, as well as a function (complexity_score) that calculates the minimum number of swaps required to convert a given string into a palindrome.


## The core functions include:
simple_palindrome function determines whether a string is a palindrome or not.
complex_palindrome(input_string): Determines whether the string can be rearranged into a palindrome.
complexity_score(input_string): Uses a two-pointer approach to compute the minimal swaps needed, handling both even-length and odd-length cases.
The Web server accepts client requests, processes them (for example, performing DNS lookups, retrieving objects via HTTP, etc.), and logs activity to a file.

# Challenges Faced:
I struggled extensively with the complexity_score function. Debugging the infinite loop issues and ensuring the correct conditions for adjacent swaps were particularly challenging, and it took me about 8 hours to arrive at the correct implementation.
No extra features were added beyond the core requirements.


# Compilation and Running Instructio
## Compilation:
No compilation is necessary as the project is implemented in Python.

## Running the Program:
Ensure that you have Python 3 installed.
Open a terminal/command prompt and navigate to the project directory.
Run the command:
python your_program_file.py
This will start the Web server.

# Example Inputs and Outputs:
## Input:
For the complexity_score function, try running it with the input string "ivicc".
## Expected Output:
The function should output 2, which is the minimum number of swaps required to convert "ivicc" into a palindrome.
## Web Server Requests:
The server logs connections and requests. For example, a request like "simple|racecar" should return "Is palindrome: True".
A request like "complex|ivicc" should return something like:
Can be rearranged to form a palindrome: True 
Complexity score: 2 (number of swaps)

# Assumptions:
The number of tries is 3.

# Design Decisions:
A two-pointer method was used for efficiency and clarity when calculating the minimum swaps.
For the Web server, threading was chosen to handle multiple client connections concurrently.
The code emphasizes clarity and simplicity, following the project guidelines and focusing on correctness.
