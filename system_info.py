#!/usr/bin/env python3
"""
Desktop/Laptop Auto Information Tool
Automatically retrieves and displays comprehensive system information.
"""

import platform
import psutil
import socket
from datetime import datetime
import sys


def get_size(bytes_value, suffix="B"):
    """
    Convert bytes to human-readable format
    """
    factor = 1024
    for unit in ["", "K", "M", "G", "T", "P"]:
        if bytes_value < factor:
            return f"{bytes_value:.2f}{unit}{suffix}"
        bytes_value /= factor
    return f"{bytes_value:.2f}PB"


def print_section(title):
    """Print a formatted section header"""
    print("\n" + "=" * 60)
    print(f" {title}")
    print("=" * 60)


def get_system_info():
    """Gather and display basic system information"""
    print_section("SYSTEM INFORMATION")
    
    uname = platform.uname()
    print(f"System: {uname.system}")
    print(f"Node Name: {uname.node}")
    print(f"Release: {uname.release}")
    print(f"Version: {uname.version}")
    print(f"Machine: {uname.machine}")
    print(f"Processor: {uname.processor}")


def get_boot_time():
    """Get system boot time"""
    print_section("BOOT TIME")
    boot_time_timestamp = psutil.boot_time()
    bt = datetime.fromtimestamp(boot_time_timestamp)
    print(f"Boot Time: {bt.year}/{bt.month}/{bt.day} {bt.hour}:{bt.minute}:{bt.second}")


def get_cpu_info():
    """Get CPU information"""
    print_section("CPU INFORMATION")
    
    print(f"Physical cores: {psutil.cpu_count(logical=False)}")
    print(f"Total cores: {psutil.cpu_count(logical=True)}")
    
    # CPU frequencies
    cpufreq = psutil.cpu_freq()
    if cpufreq:
        print(f"Max Frequency: {cpufreq.max:.2f}MHz")
        print(f"Min Frequency: {cpufreq.min:.2f}MHz")
        print(f"Current Frequency: {cpufreq.current:.2f}MHz")
    
    # CPU usage
    print(f"CPU Usage Per Core:")
    for i, percentage in enumerate(psutil.cpu_percent(percpu=True, interval=1)):
        print(f"  Core {i}: {percentage}%")
    print(f"Total CPU Usage: {psutil.cpu_percent()}%")


def get_memory_info():
    """Get memory information"""
    print_section("MEMORY INFORMATION")
    
    # RAM
    svmem = psutil.virtual_memory()
    print(f"Total: {get_size(svmem.total)}")
    print(f"Available: {get_size(svmem.available)}")
    print(f"Used: {get_size(svmem.used)}")
    print(f"Percentage: {svmem.percent}%")
    
    # SWAP
    print("\nSWAP Memory:")
    swap = psutil.swap_memory()
    print(f"Total: {get_size(swap.total)}")
    print(f"Free: {get_size(swap.free)}")
    print(f"Used: {get_size(swap.used)}")
    print(f"Percentage: {swap.percent}%")


def get_disk_info():
    """Get disk information"""
    print_section("DISK INFORMATION")
    
    print("Partitions and Usage:")
    partitions = psutil.disk_partitions()
    for partition in partitions:
        print(f"\n  Device: {partition.device}")
        print(f"  Mountpoint: {partition.mountpoint}")
        print(f"  File system type: {partition.fstype}")
        try:
            partition_usage = psutil.disk_usage(partition.mountpoint)
            print(f"  Total Size: {get_size(partition_usage.total)}")
            print(f"  Used: {get_size(partition_usage.used)}")
            print(f"  Free: {get_size(partition_usage.free)}")
            print(f"  Percentage: {partition_usage.percent}%")
        except PermissionError:
            print("  [Permission Denied]")
    
    # Disk I/O statistics
    disk_io = psutil.disk_io_counters()
    if disk_io:
        print(f"\nTotal Disk I/O since boot:")
        print(f"  Read: {get_size(disk_io.read_bytes)}")
        print(f"  Write: {get_size(disk_io.write_bytes)}")


def get_network_info():
    """Get network information"""
    print_section("NETWORK INFORMATION")
    
    # Hostname and IP
    hostname = socket.gethostname()
    try:
        ip_address = socket.gethostbyname(hostname)
        print(f"Hostname: {hostname}")
        print(f"IP Address: {ip_address}")
    except (socket.gaierror, socket.error) as e:
        print(f"Hostname: {hostname}")
        print(f"IP Address: Unable to retrieve ({str(e)})")
    
    # Network interfaces
    print("\nNetwork Interfaces:")
    if_addrs = psutil.net_if_addrs()
    for interface_name, interface_addresses in if_addrs.items():
        print(f"\n  Interface: {interface_name}")
        for address in interface_addresses:
            if str(address.family) == 'AddressFamily.AF_INET':
                print(f"    IP Address: {address.address}")
                print(f"    Netmask: {address.netmask}")
                print(f"    Broadcast IP: {address.broadcast}")
            elif str(address.family) == 'AddressFamily.AF_PACKET':
                print(f"    MAC Address: {address.address}")
                print(f"    Netmask: {address.netmask}")
                print(f"    Broadcast MAC: {address.broadcast}")
    
    # Network I/O statistics
    net_io = psutil.net_io_counters()
    if net_io:
        print(f"\nTotal Network I/O since boot:")
        print(f"  Bytes Sent: {get_size(net_io.bytes_sent)}")
        print(f"  Bytes Received: {get_size(net_io.bytes_recv)}")


def get_battery_info():
    """Get battery information (if available)"""
    battery = psutil.sensors_battery()
    if battery:
        print_section("BATTERY INFORMATION")
        print(f"Battery Percentage: {battery.percent}%")
        print(f"Power Plugged: {'Yes' if battery.power_plugged else 'No'}")
        if not battery.power_plugged:
            hours, remainder = divmod(battery.secsleft, 3600)
            minutes, seconds = divmod(remainder, 60)
            print(f"Battery Left: {int(hours)}h {int(minutes)}m {int(seconds)}s")


def main():
    """Main function to display all system information"""
    print("\n" + "=" * 60)
    print(" DESKTOP/LAPTOP AUTO INFORMATION TOOL")
    print(" Gathering System Information...")
    print("=" * 60)
    
    try:
        get_system_info()
        get_boot_time()
        get_cpu_info()
        get_memory_info()
        get_disk_info()
        get_network_info()
        get_battery_info()
        
        print("\n" + "=" * 60)
        print(" Information gathering complete!")
        print("=" * 60 + "\n")
        
    except KeyboardInterrupt:
        print("\n\nOperation cancelled by user.")
        sys.exit(0)
    except Exception as e:
        print(f"\n\nError: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()
