from colorama import Fore
import socket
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
            command = str(input('Shell> '))
            conn.sendall(command.encode())
            output = conn.recv(3000)
            if not output:
                print(Fore.RED + '[!] Connection terminated')
                break
            print(output.decode())
        except ConnectionAbortedError:
            print(Fore.RED + '[!] Connection aborted')
        except ConnectionResetError:
            print(Fore.RED + '[!] Connection was reset')