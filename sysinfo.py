import os 
import psutil
import platform
import json
from datetime import datetime

def get_cpu_info():
    cpu_count = psutil.cpu_count(logical=True)
    cpu_freq = psutil.cpu_freq()
    cpu_usage = psutil.cpu_percent(interval=1)
    return {
        "CPU Cores": cpu_count,
        "Maxima frecuencia (MHz)": f"{cpu_freq.max:.2f}",
        "Frecuencia actual (MHz)": f"{cpu_freq.current:.2f}",
        "Uso de la CPU (%)": cpu_usage
    }
    
def get_mem_info():
    virtual_mem = psutil.virtual_memory()
    swap_mem = psutil.swap_memory()
    return {
        "Memoria total (GB)": f"{virtual_mem.total / (1024 ** 3):.2f}",
        "Memoria disponible (GB)": f"{virtual_mem.available / (1024 ** 3):.2f}",
        "Memoria en uso (%)": f"{virtual_mem.percent}",
        "Total de memoria en Swap (GB)": f"{swap_mem.total / (1024 ** 3):.2f}",
        "Swap en uso (GB)": f"{swap_mem.used / (1024 ** 3):.2f}",
        "Swap en uso (%)": f"{swap_mem.percent}"
    }
    
def get_disk_info():
    disk_partitions = psutil.disk_partitions()
    disk_info = {}
    for partition in disk_partitions:
        try:
            usage = psutil.disk_usage(partition.mountpoint)
            disk_info[partition.device] = {
                "Punto de montaje ": partition.mountpoint,
                "File system": partition.fstype,
                "Tamaño total (GB)": f"{usage.total / (1024 ** 3):.2f}",
                "Tamaño usado (GB)": f"{usage.used / (1024 ** 3):.2f}",
                "Tamaño libre (GB)": f"{usage.free / (1024 ** 3):.2f}",
                "Usado (%)": f"{usage.percent}"
                }
        except PermissionError:
            disk_info[partition.device] = "Permission denied."
    return disk_info

def get_network_info():
    net_io = psutil.net_io_counters()
    return {
        "Bytes enviados (MB)": f"{net_io.bytes_sent / (1024 ** 3):.2f}",
        "Bytes recibidos (MB)": f"{net_io.bytes_recv / (1024 ** 3):.2f}"
    }

def get_system_info():
    system = platform.system()
    node = platform.node()
    release = platform.release()
    version = platform.version()
    architecture = platform.architecture()[0]
    return {
        "Operating system": system,
        "Node name": node,
        "OS release": release,
        "OS Version": version,
        "Architecture": architecture
    }
    
def get_boot_time():
    boot_time = datetime.fromtimestamp(psutil.boot_time())
    uptime = datetime.now() - boot_time
    return {
        "Boot Time": boot_time.strftime("%Y-%m-%d %H:%M:%S"),
        "Uptime": str(uptime).split('.')[0]  # Saca los microsegundos
    }

def display_info(info):
    print("\nInformación del sistema\n")
    for key,value in info.items():
        print(f"{key}")
        if isinstance(value, dict):
            print(f"{key}")
            for sub_key, sub_value in value.items():
                print(f" {sub_key}: {sub_value}")
        else:
            print(f" {key}: {value}")

def save_info_to_file(info, file_format="text"):
    filename = f"system_info.{file_format}"
    if file_format == "text":
        with open(filename, "w") as file:
            for key, value in info.items():
                file.write(f"{key}:\n")
                if isinstance(value, dict):
                    for sub_key, sub_value in value.items():
                        file.write(f" {sub_key}: {sub_value}\n")
                else:
                    file.write(f"{value}\n")
                file.write("\n")
    elif file_format == "json":
        with open(filename, "w") as file:
            json.dump(info, file, indent=4)
        print(f"La informacion del sistema fue guardada a {filename}")
        
def main():
    print("Bienvenido al script de la informacion del sistema de Chuuky!")
    info = {
        "Información de la CPU": get_cpu_info(),
        "Información de la memoria": get_mem_info(),
        "Información del disco": get_disk_info(),
        "Informacíon de la red": get_network_info(),
        "Información del sistema": get_system_info(),
        "Información del tiempo en booteo": get_boot_time(),
    }
    
    display_info(info)
    
    save_option = input("\nWould you like to save this information to a file? (yes/no): ").strip().lower()
    if save_option in ["yes", "y"]:
        format_option = input("Choose file format (text/json): ").strip().lower()
        if format_option not in ["text", "json"]:
            format_option = "text"
        save_info_to_file(info, file_format=format_option)
    else:
        print("Muchas gracias por usar el script de Chuuky!")

if __name__ == "__main__":
    main()