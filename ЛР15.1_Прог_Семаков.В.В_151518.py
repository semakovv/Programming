import argparse, os, re, datetime

parser = argparse.ArgumentParser()

parser.add_argument("fc", help="Консольный файловый менеджер")
parser.add_argument("-c", "--create", type=str, help="Создание файла")
parser.add_argument("-d", "--delete", type=str, help="Удаление файла")
parser.add_argument("-r", "--read", type=str, help="Чтение файла")
parser.add_argument("-R", "--replace", type=str, help="Изменение файла")
parser.add_argument("-s", "--search", type=str, help="Поиск файла")

args = parser.parse_args()


if args.fc:
    cwd = os.getcwd()
    if args.create:  # Создание файла
        path = os.path.join(cwd, args.create)
        if not os.path.exists(path):
            with open(path, "w") as w:
                w.write(f"{args.fc}")
    if args.delete:  # Удаление файла
        path = os.path.join(cwd, args.delete)
        if os.path.isfile(path):
            os.remove(path)
    if args.read:  # Чтение файла
        path = os.path.join(cwd, args.read)
        if os.path.isfile(path):
            with open(path, "r") as r:
                read = r.read()
            print(read)
    if args.replace:  # Изменение файла
        path = os.path.join(cwd, args.replace)
        if os.path.isfile(path):
            with open(path, "w") as w:
                w.write(f"{args.fc}")

    if args.search:  # Поиск файла
        req = args.search


        date_request = None

        try:
            date_request = datetime.datetime.strptime(req, "%Y-%m-%d").date()
        except ValueError:
            pass

        # тип запроса
        if req.endswith("kb") and req[:-2].isdigit():
            kind = "size"
        elif date_request is not None:
            kind = "date"
        elif req.startswith("."):
            kind = "ext"
        else:
            kind = "substr"

        found = False
        for i in os.listdir(cwd):
            full = os.path.join(cwd, i)
            if not os.path.isfile(full):
                continue
            stat = os.stat(full)        
            end = "".join(re.findall(r"\.\w+$", i))
            date_answer = datetime.date.fromtimestamp(stat.st_mtime)
            size_answer = str(stat.st_size // 1024) + "kb"

            if kind == "substr" and req in i:
                print(i)
                found = True
            elif kind == "ext" and req == end:
                print(i)
                found = True
            elif kind == "date" and date_request == date_answer:
                print(i)
                found = True
            elif kind == "size" and req == size_answer:
                print(i)
                found = True

        if not found:
            print("Формы поиска:\n-'часть имени'\n-'.(расширение)'\n-'(год)-(месяц)-(день)'\n-'(размер в килобайтах)kb'")