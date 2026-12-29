import platform #get info of os
import psutil


print("Processor : ", platform.processor)
print("Architecture  : ", platform.machine)
print("Physical course: ", psutil.cpu_count(logical=False))
print("logical course: ", psutil.cpu_count(logical=True))

RAM = psutil.virtual_memory()
print("Total RAM: ", RAM.total/(1024**3 ),"GB")
HDD = psutil.disk_usage("/")
print("Total disk size", HDD.total/(1024 **3),"GB")
print("used disk size", HDD.used/(1024 **3),"GB")
print("free disk size", HDD.free/(1024 **3),"GB")
