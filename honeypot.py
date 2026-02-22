import socket
import datetime

HOST = '0.0.0.0'
PORT = 23 # The standard Telnet port
LOG_FILE = 'honeypot.log'

def log_interaction(client_address, data):
    """Logs the interaction to a file with a timestamp."""
    timestamp = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    with open(LOG_FILE, 'a') as f:
        f.write(f"[{timestamp}] - Connection from {client_address[0]}:{client_address[1]}\\n")
        f.write(f"  -> Received: {data.decode(errors='ignore').strip()}\\n")

def handle_client(conn, addr):
    """Handles a single client connection to the honeypot."""
    print(f"[+] Connection from {addr[0]}:{addr[1]}")

    try:
        # Send a fake login prompt
        conn.sendall(b'Username: ')
        username = conn.recv(1024)
        log_interaction(addr, b'Username: ' + username)

        conn.sendall(b'Password: ')
        password = conn.recv(1024)
        log_interaction(addr, b'Password: ' + password)

        # Give a fake failure message and close
        conn.sendall(b'\\nLogin incorrect\\n')

    except socket.error as e:
        print(f"[-] Socket error with {addr[0]}: {e}")
    finally:
        conn.close()
        print(f"[-] Connection from {addr[0]}:{addr[1]} closed.")


def main():
    """Main function to start the honeypot server."""
    print("--- Simple Python Telnet Honeypot ---")
    print(f"[*] Listening on {HOST}:{PORT}")
    print(f"[*] Logging interactions to {LOG_FILE}")

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        s.bind((HOST, PORT))
        s.listen()

        while True:
            try:
                conn, addr = s.accept()
                # In a real application, you'd use threading to handle multiple clients.
                # For this simple honeypot, we handle them sequentially.
                handle_client(conn, addr)
            except KeyboardInterrupt:
                print("\\n[!] Honeypot shutting down.")
                break
            except Exception as e:
                print(f"[-] An unexpected error occurred: {e}")

if __name__ == '__main__':
    main()
