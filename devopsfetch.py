import argparse
import subprocess
import time
import os

# ---------------------------
# Utility functions
# ---------------------------
def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def show_ports():
    print("=== Active Ports ===")
    subprocess.run(["ss", "-tuln"], check=False)
    print()

def show_docker(container=None):
    print("=== Docker Info ===")
    cmd = ["docker", "ps"]
    if container:
        cmd = ["docker", "inspect", container]
    subprocess.run(cmd, check=False)
    print()

def show_nginx():
    print("=== Nginx Status ===")
    subprocess.run(["systemctl", "status", "nginx"], check=False)
    print()

def show_users():
    print("=== Logged-in Users ===")
    subprocess.run(["who"], check=False)
    print()

# ---------------------------
# Argument parsing
# ---------------------------
parser = argparse.ArgumentParser(description="DevOpsFetch tool")
parser.add_argument("-p", "--port", action="store_true", help="Show active ports")
parser.add_argument("-d", "--docker", nargs="?", const=True, help="Show Docker info (optional container name)")
parser.add_argument("-n", "--nginx", action="store_true", help="Show Nginx status")
parser.add_argument("-u", "--users", action="store_true", help="Show logged-in users")
parser.add_argument("-t", "--time", type=int, help="Continuous monitoring interval in seconds")
parser.add_argument("--monitor", action="store_true", help="Enable continuous monitoring mode (default: 5s interval)")

args = parser.parse_args()

# ---------------------------
# Main check runner
# ---------------------------
def run_checks():
    clear_screen()
    print("==== DevOpsFetch Dashboard ====\n")
    if args.port:
        show_ports()
    if args.docker:
        show_docker(args.docker if args.docker is not True else None)
    if args.nginx:
        show_nginx()
    if args.users:
        show_users()
    print("-------------------------------")
    print("Press Ctrl+C to stop monitoring.\n")

# ---------------------------
# Monitoring logic
# ---------------------------
if args.monitor or args.time:
    interval = args.time if args.time else 5
    try:
        while True:
            run_checks()
            time.sleep(interval)
    except KeyboardInterrupt:
        print("\nMonitoring stopped by user.")
else:
    run_checks()

