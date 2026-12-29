import platform #get info of os
import psutil


print("Processor : ", platform.processor)
print("Architecture  : ", platform.machine)
print("Physical course: ", psutil.cpu_count(logical=False))
print("logical course: ", psutil.cpu_count(logical=True))