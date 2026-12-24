import argparse, subprocess, os

parser = argparse.ArgumentParser()

parser.add_argument("-l", "--list", help="Вывод запущенных процессов", action="store_true")
parser.add_argument("-r", "--run", help="Запуск процессов")
parser.add_argument("-k", "--kill", help="Завершение процессов")

args = parser.parse_args()

system = os.name


if system == "nt":
    if args.list:
        result = subprocess.run(["tasklist"], stdout=subprocess.PIPE)
        print(result.stdout.decode("cp866"))
    if args.run:
        subprocess.run(f"start {args.run}", shell=True)
    if args.kill:
        result = subprocess.run(["taskkill", "/F", "/im", args.kill], stdout=subprocess.PIPE)
        print(result.stdout.decode("cp866"))
else:
    if args.list:
        subprocess.run(["ps"])
    if args.run:
        subprocess.run(["systemctl", "enable", args.run])
    if args.kill:
        subprocess.run(["systemctl", "disable", args.kill])
