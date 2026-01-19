from cli import show_cli
from server import start_server
from payload_gen import generate_payload
import argparse


parser = argparse.ArgumentParser(description="A command and control server tool")

parser.add_argument('-p', '--port', type=int, default=8000, help='The port you want to listen on')
parser.add_argument('-P', '--payload', type=str, default='payload', help='The name for your payload (without extension)')
parser.add_argument('-G', '--generatepayload', action='store_true', help='Generate payload')
parser.add_argument('-i', '--ip', type=str, required=True, help='The IP the target will connect to')

args = parser.parse_args()

payload_name = args.payload
ip = str(args.ip)
port = args.port

show_cli()

if args.generatepayload:
    generate_payload(payload_name, ip, port)

start_server(port)