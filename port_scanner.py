import socket
import threading

def scan_ports(target, port):
    try: 
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1) # 1 second timeout
        result = sock.connect_ex((target, port))
        if result == 0:
            print(f"Port {port} is open")
        sock.close()
    except:
        pass 


def main():
    target = input("Enter the IP or domain: ")
    start_port = int(input("Start port (e.g. 1): ")) 
    end_port = int(input("End port (e.g. 1024):"))

    print(f"Scanning {target} from port {start_port} to {end_port}...\n")


    threads = []
    for port in range(start_port, end_port + 1):
        thread = threading.Thread(target=scan_ports, args=(target, port))
        threads.append(thread)
        thread.start()


# Wait for all threads to complete
    for thread in threads:
        thread.join()

    print("\nScan complete.")

    
if __name__ == "__main__":
    main()

# This code is a simple port scanner that checks if ports on a given target are open or closed.
