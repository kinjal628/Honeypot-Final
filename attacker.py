import socket

def attack():
    try:
        s = socket.socket()
        s.connect(('127.0.0.1', 8888))  # ✅ Port 8888

        # Read Welcome + Login Prompt
        print(s.recv(1024).decode(), end="") 
        
        user = input("") 
        s.send(user.encode())

        # Read Password Prompt
        print(s.recv(1024).decode(), end="") 
        
        password = input("")
        s.send(password.encode())

        # Read Success Message
        print(s.recv(1024).decode())

        # Shell Loop
        while True:
            data = s.recv(1024).decode()
            print(data, end="")
            
            cmd = input("")
            s.send(cmd.encode())
            
            if cmd == "exit":
                break
    except Exception as e:
        print(f"\n❌ Connection Error: {e}")
    finally:
        s.close()

attack()