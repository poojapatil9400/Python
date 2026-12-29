import os   #OS is module

# getident (we cant fetch the parentident number)
def Demo():
    print("PID is :", os.getpid())

print("PID is :", os.getpid())
Demo()