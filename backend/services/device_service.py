import socket
import ipaddress

class DeviceService:
    @staticmethod
    def scan_network(range_limit=20):
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.connect(("8.8.8.8", 80))
            local_ip = s.getsockname()[0]
            s.close()
            
            network = ipaddress.IPv4Network(f"{local_ip}/24", strict=False)
            found_devices = []
            
            for i in range(1, range_limit + 1):
                ip = str(network.network_address + i)
                if ip == local_ip: continue
                
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(0.2)
                if sock.connect_ex((ip, 5555)) == 0:
                    found_devices.append({"ip": ip, "port": 5555})
                sock.close()
            
            return found_devices, local_ip
        except Exception:
            return [], "127.0.0.1"
