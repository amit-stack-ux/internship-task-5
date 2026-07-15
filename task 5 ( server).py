import socket
import threading
from datetime import datetime

# Server configuration
HOST = '127.0.0.1'  # Localhost
PORT = 55555

# List to keep track of connected clients
clients = []
usernames = []

def broadcast(message, sender_client=None):
    """Sends a message to all connected clients except the sender."""
    for client in clients:
        if client != sender_client:
            try:
                client.send(message)
            except Exception:
                # Remove broken connections
                remove_client(client)

def remove_client(client):
    """Removes a client from the tracking lists safely."""
    if client in clients:
        index = clients.index(client)
        username = usernames[index]
        
        clients.remove(client)
        usernames.remove(username)
        client.close()
        
        # Notify others about the disconnection
        timestamp = datetime.now().strftime("%H:%M")
        disconnect_msg = f"[{timestamp}] 📢 System: {username} has left the chat.".encode('utf-8')
        print(disconnect_msg.decode('utf-8'))
        broadcast(disconnect_msg)

def handle_client(client):
    """Handles communication for a specific connected client."""
    # First message received is always the username
    try:
        username = client.recv(1024).decode('utf-8')
        usernames.append(username)
        clients.append(client)
        
        timestamp = datetime.now().strftime("%H:%M")
        join_msg = f"[{timestamp}] 📢 System: {username} joined the chat!".encode('utf-8')
        print(join_msg.decode('utf-8'))
        broadcast(join_msg, client)
    except Exception:
        client.close()
        return

    while True:
        try:
            # Receive message from client
            message = client.recv(1024)
            if not message:
                break
                
            # Broadcast the message to everyone else
            broadcast(message, client)
        except Exception:
            break
            
    remove_client(client)

def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen()
    
    print(f"⚡ Server is running and listening on {HOST}:{PORT}...")
    
    while True:
        client, address = server.accept()
        print(f"🤝 Connected securely with physical address {str(address)}")
        
        # Start a dedicated thread for handling this client
        thread = threading.Thread(target=handle_client, args=(client,))
        thread.start()

if __name__ == "__main__":
    main()
