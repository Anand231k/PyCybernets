import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))



from modules.Network_scan import NetworkScanner

scan=NetworkScanner()
print("Scanning localhost")
print(scan.scan_ports("127.0.0.1"))