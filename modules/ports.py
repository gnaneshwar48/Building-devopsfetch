import psutil
from tabulate import tabulate

def list_ports():
    connections = psutil.net_connections(kind='inet')
    table = []
    for conn in connections:
        table.append([
            conn.laddr.ip, conn.laddr.port, conn.status, conn.pid
        ])
    headers = ["IP", "Port", "Status", "PID"]
    print(tabulate(table, headers=headers, tablefmt="grid"))

def port_details(port):
    connections = psutil.net_connections(kind='inet')
    table = [c for c in connections if c.laddr.port == port]
    if not table:
        print(f"No connection found for port {port}")
        return
    formatted = [[c.laddr.ip, c.laddr.port, c.status, c.pid] for c in table]
    print(tabulate(formatted, headers=["IP", "Port", "Status", "PID"], tablefmt="grid"))
