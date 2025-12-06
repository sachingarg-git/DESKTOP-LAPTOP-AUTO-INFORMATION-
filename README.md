# DESKTOP/LAPTOP AUTO INFORMATION

A comprehensive Python-based tool that automatically retrieves and displays detailed system information about your desktop or laptop computer.

## Features

This tool provides detailed information about:

- **System Information**: OS type, version, architecture, processor details
- **Boot Time**: System startup time
- **CPU Information**: 
  - Physical and logical core counts
  - CPU frequency (min, max, current)
  - Per-core and overall CPU usage
- **Memory Information**:
  - RAM (total, available, used, percentage)
  - Swap memory statistics
- **Disk Information**:
  - All disk partitions and their mount points
  - Disk usage statistics (total, used, free, percentage)
  - Disk I/O statistics
- **Network Information**:
  - Hostname and IP address
  - All network interfaces with IP and MAC addresses
  - Network I/O statistics
- **Battery Information** (for laptops):
  - Battery percentage
  - Power plug status
  - Remaining battery time

## Requirements

- Python 3.6 or higher
- psutil library

## Installation

1. Clone this repository:
```bash
git clone https://github.com/sachingarg-git/DESKTOP-LAPTOP-AUTO-INFORMATION-.git
cd DESKTOP-LAPTOP-AUTO-INFORMATION-
```

2. Install the required dependencies:
```bash
pip install -r requirements.txt
```

Or install manually:
```bash
pip install psutil
```

## Usage

Run the script from the command line:

```bash
python system_info.py
```

Or make it executable (Linux/Mac):
```bash
chmod +x system_info.py
./system_info.py
```

## Example Output

```
============================================================
 DESKTOP/LAPTOP AUTO INFORMATION TOOL
 Gathering System Information...
============================================================

============================================================
 SYSTEM INFORMATION
============================================================
System: Linux
Node Name: hostname
Release: 5.15.0
Version: #1 SMP
Machine: x86_64
Processor: x86_64

============================================================
 CPU INFORMATION
============================================================
Physical cores: 4
Total cores: 8
Max Frequency: 3600.00MHz
Current Frequency: 2800.00MHz
CPU Usage Per Core:
  Core 0: 15.2%
  Core 1: 10.5%
  ...
Total CPU Usage: 12.5%

...and more
```

## Platform Support

This tool works on:
- Windows
- Linux
- macOS

## License

This project is open source and available for use.

## Contributing

Contributions are welcome! Feel free to submit issues or pull requests.

## Author

Sachin Garg
