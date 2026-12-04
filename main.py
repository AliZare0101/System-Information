import platform
import psutil


#نمایش منو
def show_menu(): 
    print("\n======== SYSTEM INFORMATION ========\n")
    print("1. System Information\n2. Ram Usage\n3. CPU Usage\n4. Disk Usage\n5. Exit\n")

#نمایش اطلاعات سیستم
def system_info():
    print("\nSystem Information selected!")
    print(f">>Name Device: {platform.node()}")
    print(f">>Operating system: {platform.system()}")
    print(f">>Release operating system: {platform.release()}")


#فضای رم
def ram_usage():
    mem = psutil.virtual_memory()

    total_mem = mem.total / (1024 ** 3)
    mem_available = mem.available / (1024 ** 3)
    mem_used = mem.used / (1024 **3)
    mem_free = mem.free / (1024 ** 3)

    print("\nRAM usage selected!")
    print(f">>Total RAM: {total_mem:.2f} GB")
    print(f">>Available RAM: {mem_available:.2f} GB")
    print(f">>Used RAM: {mem_used:.2f} GB")
    print(f">>Free usage RAM: {mem_free:.2f} GB")
    print(f">>Precent used RAM: {mem.percent} %")

#فضای پردازنده
def cpu_usage():
    print("\nCPU usage selected!")

    cpu_percent = psutil.cpu_percent(interval=1)
    print(f">>total cpu: {cpu_percent:.1f}")

    freq = psutil.cpu_freq()
    print(f"\n>>Now frequency: {freq.current:.2f} MHz")
    print(f">>Minimum frequency: {freq.min} MHz")
    print(f">>Maximum frequency: {freq.max} MHz\n")
    logical_cores = psutil.cpu_count(logical=True)
    print(f">>Number of cpu core: {logical_cores}")

    physical_cores = psutil.cpu_count(logical=False)
    print(f">>Number of cpu core: {physical_cores}")





#فضای هارد
def disk_usage():
    print("\nDisk usage selected!\n")
    part = psutil.disk_usage("/")
    total_gb = part.total / (1024 ** 3)
    used_gb = part.used / (1024 ** 3)
    free_bg = part.free / (1024 ** 3)

    print(f">>Total space: {total_gb:.2f} GB")
    print(f">>Used space: {used_gb:.2f} GB")
    print(f">>Free space: {free_bg:.2f} GB")
    print(f">>Percent space: {part.percent}%")



while True:
    
    show_menu()

    try:
        choose = int(input("choose an option: "))
    except ValueError:
        print("please Enter number!")
        continue

    if choose == 1:
        system_info()
    elif choose == 2:
        ram_usage()
    elif choose == 3:
        cpu_usage()
    elif choose == 4:
        disk_usage()
    elif choose == 5:
        print("Goodbye!\n")
        break
    else:
        print("Invalid option!\n")





