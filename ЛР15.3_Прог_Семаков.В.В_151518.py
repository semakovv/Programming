import subprocess

flag_1 = False
flag_2 = False
ip_area = input("Введите диапазон адресов: ")

if "-" in ip_area:
    lst_ips = ip_area.split("-")
    ip_first = lst_ips[0].split(".")
    ip_last = lst_ips[1].split(".")

    def ip_pattern(IP, FLAG):
        if len(IP) == 4:
            for i in IP:
                if i.isdigit() and 0 <= int(i) <= 255:
                    FLAG = True
                else:
                    FLAG = False
                    break
            return FLAG
        else:
            return False

    flag_1 = ip_pattern(ip_first, flag_1)
    flag_2 = ip_pattern(ip_last, flag_2)

    if flag_1 and flag_2:
        if ip_first[:3] == ip_last[:3]:
            for i in range(int(ip_first[-1]), int(ip_last[-1]) + 1):
                ip = ip_first.copy()
                ip[-1] = str(i)
                ip = ".".join(ip)
                process = subprocess.run(["ping", ip], stdout=subprocess.PIPE)
                if process.returncode == 0:
                    print("Удача", ip)
                else:
                    print("Неудача", ip)
        else:
            print("Первые три октета должны совпадать")
    else:
        print("Некорректный IP в диапазоне")
else:
    print("Нужен диапазон через - (пример: 192.168.1.1-192.168.1.10)")