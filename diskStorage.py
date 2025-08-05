import shutil



print(shutil.disk_usage('/'))

usage = shutil.disk_usage('/')
total = usage.total / (1024 ** 3)  # Convert to GB
print(f"Total disk space: {total:.2f} GB")
free = usage.free / (1024 ** 3)  # Convert to GB
print(f"Free disk space: {free:.2f} GB")
used = usage.used / (1024 ** 3)  # Convert to GB
print(f"Used disk space: {used:.2f} GB")




def check_disk_usage(disk='/'):
    usage = shutil.disk_usage(disk)

    percentage_used = (usage.used / usage.total) * 100
    print(f"Disk used: {percentage_used:.2f}%")


check_disk_usage()






def check_disk_free(disk='/'):
    usage = shutil.disk_usage(disk)

    percentage_free = (usage.free / usage.total) * 100
    print(f"Disk free: {percentage_free:.2f}%")


check_disk_free()