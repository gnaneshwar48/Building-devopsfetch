import os
from tabulate import tabulate

NGINX_CONF_PATH = "/etc/nginx/sites-available/"

def list_nginx_domains():
    domains = []
    if os.path.exists(NGINX_CONF_PATH):
        for file in os.listdir(NGINX_CONF_PATH):
            with open(os.path.join(NGINX_CONF_PATH, file)) as f:
                for line in f:
                    if line.strip().startswith("server_name"):
                        domains.append([file, line.strip()])
    print(tabulate(domains, headers=["Config File", "Domain"], tablefmt="grid"))

def domain_details(domain_name):
    path = os.path.join(NGINX_CONF_PATH, domain_name)
    if os.path.exists(path):
        with open(path) as f:
            print(f.read())
    else:
        print(f"No configuration found for domain: {domain_name}")
