import socket
import threading
import sys
from datetime import datetime

# Client configuration
HOST = '127.0.0.1'
PORT = 55555

def receive_messages(client_socket):
    """Continuously listens for messages from the server."""
    while True:
        try:
            message = client_socket.recv(1024).decode('utf-8')
            if message:
                # Clear the current input line visual artifact and print message
                sys.stdout.write('\r' + message + '\n> ')
                sys.stdout.flush()
            else:
                break
        except Exception:
            print("\n❌ Connection to the server was lost.")
            break
    print("Goodbye!")
    client_socket.close()
    sys.exit()

def main():
    print("=== Multi-User Command-Line Chat ===")
    username = input("Enter your username: ").strip()
    while not username:
        username = input("Username cannot be empty. Enter username: ").strip()

    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    try:
        client.connect((HOST, PORT))
    except Exception as e:
        print(f"❌ Unable to connect to server: {e}")
        return

    # Send the username to the server right after connecting
    client.send(username.encode('utf-8'))

    # Start a thread to listen for incoming messages smoothly
    receive_thread = threading.Thread(target=receive_messages, args=(client,))
    receive_thread.daemon = True
    receive_thread.start()

    # Main loop to read user input and send it out
    while True:
        try:
            msg_content = input("> ")
            if msg_content.lower() == 'exit':
                break
            
            if msg_content.strip():
                timestamp = datetime.now().strftime("%H:%M")
                formatted_message = f"[{timestamp}] {username}: {msg_content}"
                client.send(formatted_message.encode('utf-8'))
        except (KeyboardInterrupt, EOFError):
            break

    print("\nDisconnecting gracefully...")
    client.close()

if __name__ == "__main__":
    main()
