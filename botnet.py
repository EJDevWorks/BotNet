import sys
import paramiko

def display_menu():
    print("1. List Bots")
    print("2. Add Bot")
    print("3. Exit")

def connect_ssh(host, port, user, password):
    try:
        ssh = paramiko.SSHClient()
        ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        ssh.connect(hostname=host, port=port, username=user, password=password, timeout=5)
        return ssh
    except Exception as e:
        print(f"Error connecting to SSH: {e}")
        return None

def add_client(botnet_clients, host, port, user, password):
    ssh = connect_ssh(host, port, user, password)
    if ssh:
        botnet_clients.append({
            "host": host,
            "port": port,
            "user": user,
            "password": password
        })
        print("Bot added successfully.")
        ssh.close()

def list_bots(botnet_clients):
    for i, bot in enumerate(botnet_clients, 1):
        print(f"{i}. Host: {bot['host']}, Port: {bot['port']}, User: {bot['user']}")

botnet_clients = []
while True:
    display_menu()
    option = input("Select an option: ")

    if option == '1':
        list_bots(botnet_clients)
    elif option == '2':
        host = input("Enter bot IP address: ")
        port = int(input("Enter bot SSH port: "))
        user = input("Enter bot SSH username: ")
        password = input("Enter bot SSH password: ")

        add_client(botnet_clients, host, port, user, password)
    elif option == '3':
        sys.exit()