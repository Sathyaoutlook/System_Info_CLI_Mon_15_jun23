print('This is the System Info Cli')


import platform
import psutil
import os

def get_system_info():
    print("=== System Info CLI ===\n")

   
    print(f"Operating System : {platform.system()} {platform.release()}")
    print(f"OS Version       : {platform.version()}")
    print(f"Machine Type     : {platform.machine()}")
    print(f"Processor        : {platform.processor()}\n")

   
    print(f"Physical Cores   : {psutil.cpu_count(logical=False)}")
    print(f"Total Cores      : {psutil.cpu_count(logical=True)}")
    print(f"CPU Usage        : {psutil.cpu_percent(interval=1)}%\n")

   
    memory = psutil.virtual_memory()
    print(f"Total RAM        : {memory.total // (1024 ** 3)} GB")
    print(f"Available RAM    : {memory.available // (1024 ** 3)} GB")
    print(f"Used RAM         : {memory.used // (1024 ** 3)} GB")
    print(f"RAM Usage        : {memory.percent}%\n")

if __name__ == "__main__":
    get_system_info()
