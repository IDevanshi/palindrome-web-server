import socket
import time

# Server configuration
SERVER_HOST = 'localhost'
SERVER_PORT = 12345

global num_retries

def start_client():
    max_retries = 3
    num_retries = 0

    """ Start the client and connect to the server. """
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:    
        while(num_retries < max_retries): # While loop for 3 tries.
            try:
                num_retries += 1 # Increment tries as it is initialized as 0
                print(f"Attempt {num_retries}: Connecting to the server...", flush=True)
                client_socket.connect((SERVER_HOST, SERVER_PORT))
                print("Connected successfully!", flush=True)
                break  # Exit loop if successful
            except:
                if(num_retries == max_retries):   # Error message if the number of retries has reached the maximum
                    print("Connection unsuccessful.", flush=True)
                    exit()  # And then exit.

                # Else retry.
                print(f"Attempt {num_retries} failed. Retrying in 5 seconds...", flush=True)
                time.sleep(5)
                
        
        # Client interaction loop
        while True:
            # Display the menu and get user input
            print("\nMenu:")
            print("1. Simple Palindrome Check")
            print("2. Complex")
            print("3. Exit")
            choice = input("Enter choice (1/2/3): ").strip()

            if choice == '1':
                input_string = input("Enter the string to check: ")
                message = f"simple|{input_string}"      # Creates a nessage to be sent to the server "|" seperates the server to seperate
                                                        # the imput string and type of palindrome check
                client_socket.send(message.encode())    # Sends message to server
                
                # Wait for and display the server response
                response = client_socket.recv(1024).decode()    # Waits for response
                print(f"Server response: {response}")           # OutPut

            elif choice == '2':                                 # Complex
                input_string = input("Enter the string to check: ")
                message = f"complex|{input_string}"      #Creates a nessage to be sent to the server "|" seperates the server to seperate
                                                            # the imput string and type of palindrome check
                client_socket.send(message.encode())    # Sends message to server
                
                # Wait for and display the server response
                response = client_socket.recv(1024).decode()    # Waits for response
                print(f"Server response: {response}")

            else:
                print("Exiting the client...")
                break

if __name__ == "__main__":
    start_client()
