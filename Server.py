import socket
import threading
import logging
from collections import Counter
import re
import time

# Set up basic logging configuration
logging.basicConfig(filename='server_log.txt', level=logging.INFO, format='%(asctime)s - %(message)s')

# Constants for the server configuration
HOST = 'localhost'
PORT = 12345

def handle_client(client_socket, client_address):
    """ Handle incoming client requests. """
    print(f"Connection from {client_address}")
    logging.info(f"Connection from {client_address}")
    
    try:
        while True:
            # Receive data from the client
            request_data = client_socket.recv(1024).decode()
            if not request_data:  # Client has closed the connection
                break

            print(f"Received request: {request_data}")
            logging.info(f"Received request: {request_data}")
            
            # Here, the request is processed to determine the response
            response = process_request(request_data)
            client_socket.send(response.encode())
            print(f"Sent response: {response}")
            logging.info(f"Sent response: {response}")
    finally:
        # Close the client connection
        client_socket.close()
        print(f"Closed connection with {client_address}")
        logging.info(f"Closed connection with {client_address}")

def process_request(request_data):
    """ Process the client's request and generate a response. """
    # Students need to parse the request and call the appropriate palindrome function
    check_type, input_string = request_data.split('|')
    input_string = ''.join(e for e in input_string if e.isalnum()).lower() # Removes all special characters, 
                                                                # and makes everything lowercase.

    # input_string = re.sub("[^A-Z]", "", input_string, 0, re.IGNORECASE) # Removing all whitespaces, special characters, and numbers
    
    if check_type == 'simple':
        result = is_palindrome(input_string)
        return f"Is palindrome: {result}"
    elif check_type == 'complex':
        result = complex_palindrome(input_string)
        swaps = complexity_score(input_string)
        return f"Can be rearranged to form a palindrome: {result} \nComplexity score: {swaps} (number of swaps)"

def is_palindrome(input_string):
    """ Check if the given string is a palindrome. """
    return input_string == input_string[::-1]


def complex_palindrome(input_string):
    # If string has an even number of characters, each letter in it should occur even number of times for it to be sorted to 
    # a palindrome
    if (len(input_string) % 2 == 0):
        frequency = Counter(input_string)
        for i in frequency:
            if (frequency[i] % 2 == 1):
                return False
        return True
    
    # If string has an odd number of characters, each letter except 1 should occur even number of times 
    # for it to be sorted to a palindrome
    else:
        temp_list = []
        frequency = Counter(input_string)

        for i in frequency:
            if (frequency[i] % 2 == 1):
                temp_list.append(frequency[i])

        print(temp_list)
        if(len(temp_list) > 1):
            return False
        return True

def complexity_score(input_string):
    """Calculate the minimum number of swaps required to form a palindrome."""
    s = list(input_string)
    n = len(s)
    swaps = 0
    left = 0
    right = n - 1

    if not complex_palindrome(input_string):
        return -1

    while left < right:
        if s[left] == s[right]:
            left += 1
            right -= 1
            continue

        # Find the rightmost character matching s[left]
        r = right
        while r > left and s[r] != s[left]:
            r -= 1

        if r == left:
            # No match found; swap with the next character (handles odd case)
            s[left], s[left + 1] = s[left + 1], s[left]
            swaps += 1
            # Do not move pointers to recheck the same left position
        else:
            # Swap s[r] with s[right] and count the swap
            s[r], s[right] = s[right], s[r]
            swaps += 1
            left += 1
            right -= 1

    return swaps

def start_server():
    """ Start the server and listen for incoming connections. """
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
        server_socket.bind((HOST, PORT))
        server_socket.listen(5)
        print(f"Server started and listening on {HOST}:{PORT}")
        logging.info(f"Server started and listening on {HOST}:{PORT}")
        
        while True:
            # Accept new client connections and start a thread for each client
            client_socket, client_address = server_socket.accept()
            threading.Thread(target=handle_client, args=(client_socket, client_address)).start()

if __name__ == '__main__':
    start_server()