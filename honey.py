import socket
import logging
import threading

# --- CONFIGURATION ---
HOST = '0.0.0.0'
PORT = 8888  # ✅ Using Port 8888 to avoid conflicts

# --- LOGGING SETUP ---
logging.basicConfig(filename='honeypot.log', level=logging.INFO, format='%(asctime)s - %(message)s')

def handle_client(client_socket, addr):
    print(f"🚨 ACTIVE ATTACK: Connection from {addr[0]}:{addr[1]}")
    logging.info(f"Connection from: {addr[0]}")

    try:
        # 1. Send Welcome Message
        client_socket.send(b"Welcome to Ubuntu 20.04.2 LTS (GNU/Linux 5.4.0-80-generic x86_64)\n")
        client_socket.send(b"Server login: ")

        # 2. Capture Username
        username = client_socket.recv(1024).decode().strip()
        logging.info(f"Attacker tried Username: {username}")
        
        client_socket.send(b"Password: ")
        
        # 3. Capture Password
        password = client_socket.recv(1024).decode().strip()
        logging.info(f"Attacker tried Password: {password}")

        print(f"⚠️  CAPTURED CREDENTIALS -> User: {username} | Pass: {password}")

        # 4. Fake Shell Loop
        client_socket.send(b"\nLogin successful.\n")
        
        while True:
            client_socket.send(b"root@server:~# ")
            cmd = client_socket.recv(1024).decode().strip()
            
            if not cmd or cmd == "exit":
                break
            
            logging.info(f"Command executed: {cmd}")
            print(f"📝 Command logged: {cmd}")

            # Fake Responses
            if cmd == "ls":
                client_socket.send(b"passwords.txt  database.sql\n")
            elif cmd == "whoami":
                client_socket.send(b"root\n")
            else:
                client_socket.send(b"bash: command not found\n")

    except Exception as e:
        print(f"Error handling client: {e}")
    finally:
        client_socket.close()

def start_honeypot():
    print(f"🍯 Honeypot ACTIVE on port {PORT}...")
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen(5)

    while True:
        client, addr = server.accept()
        # Start a new thread for the attacker
        t = threading.Thread(target=handle_client, args=(client, addr))
        t.start()

if __name__ == '__main__':
    start_honeypot()