import psutil

def check_cpu_threshold():
    cpu_threshold = int(input("Enter the CPU Threshold"))

    current_cpu = psutil.cpu_percent(interval=1)
    print("current cpu %: ",current_cpu)
    if current_cpu > cpu_threshold:
        print("CPU alert Email sent..")
    else:
        print("CPU in safe state")
check_cpu_threshold()
