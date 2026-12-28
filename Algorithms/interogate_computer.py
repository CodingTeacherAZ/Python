import platform
import os
import socket

print("System:", platform.system())
print("Machine:", platform.machine())
print("Logical CPUs:", os.cpu_count())
print("Current Working Directory:", os.getcwd())
print("Host:", socket.gethostname())