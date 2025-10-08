import subprocess
from tabulate import tabulate

def list_users():
    output = subprocess.check_output(["last", "-a"]).decode()
    lines = output.strip().split("\n")
    table = [line.split() for line in lines[:10]]  # Top 10 recent logins
    print(tabulate(table, headers=["User", "TTY", "Host", "Login", "Logout", "Duration"], tablefmt="grid"))

def user_details(username):
    output = subprocess.check_output(["last", username]).decode()
    print(output)

# Example usage:
if __name__ == "__main__":
    print("Listing last 10 users:\n")
    list_users()
    
    print("\nDetails for user 'root':\n")
    user_details("root")
