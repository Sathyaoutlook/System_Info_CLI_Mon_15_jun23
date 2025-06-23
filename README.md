# System Info CLI

This is a Python-based command-line tool to display detailed system information including OS, CPU, and RAM.

## Features
- Shows OS version and architecture
- Displays number of CPU cores and CPU usage
- Reports total, available, and used RAM

## How to Run

1. Run the setup script:
    ```
    setup_env.bat
    ```

2. Activate the virtual environment:
    ```
    venv\Scripts\activate
    ```

3. Run the script:
    ```
    python main.py
    ```

## Example Output
```
=== System Info CLI ===

Operating System : Windows 10
OS Version : 10.0.19045
Machine Type : AMD64
Processor : Intel(R) Core(TM) i5-1035G1

Physical Cores : 4
Total Cores : 8
CPU Usage : 12.5%

Total RAM : 16 GB
Available RAM : 10 GB
Used RAM : 6 GB
RAM Usage : 37.5%
```