import subprocess

flag_1 = False
flag_2 = False
ip_area = input("Введите диапозон адрессов: ")
lst_ips = ip_area.split("-")
# print(lst_ips)
ip_first = lst_ips[0].split(".")
ip_last = lst_ips[1].split(".")
# print(ip_first, ip_last, sep = "\n")
def ip_pattern(IP, FLAG):
    if len(IP) == 4: 
        for i in IP:
            if 0 <= int(i) <= 255 and i.isdigit():
                FLAG = True
            else:
                FLAG = False
                break
        return FLAG

flag_1 = ip_pattern(ip_first, flag_1)
flag_2 = ip_pattern(ip_last, flag_2)
if flag_1 and flag_2:
    for i in range(int(ip_first[-1]), int(ip_last[-1]) + 1):
        ip = ip_first
        ip[-1] = str(i)
        ip = ".".join(ip)
        process = subprocess.run(["ping", f"{ip}"], stdout=subprocess.PIPE)
if process.returncode == 0:
    print("Удача")
else:
    print("Неправильнный ввод")



