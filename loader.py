import requests, random, string, time, sys, os

u = 'mikusearchapi.loca.lt'
token = ''.join(random.choices(string.ascii_letters + string.digits, k=64))

b = """
┌──────────────────────────────────────────┐
│ Подключение к серверу...                 │
└──────────────────────────────────────────┘
"""
print(b)

time.sleep(0.6)

try:
    r = requests.get(f"https://{u}/r", headers={"X-Pid": token, "X-M": str(int(time.time()))}, timeout=10)
    if r.status_code != 200:
        print("Ошибка подключения"); sys.exit(1)
except:
    print("Не удалось подключиться"); sys.exit(1)

os.system('cls' if os.name == 'nt' else 'clear')

while True:
    b = requests.get(f"https://{u}/p", headers={"X-Pid": token}, timeout=8)
    if b.status_code == 200:
        print(b.text, end='', flush=True)

    p = "[~root]Input > "
    try:
        pr = requests.get(f"https://{u}/pr", headers={"X-Pid": token}, timeout=6)
        if pr.status_code == 200:
            p = pr.text
    except:
        pass

    q = input(p).strip()
    if q.lower() in {'exit','quit','q',''}:
        if q == '': continue
        break

    r2 = requests.get(f"https://{u}/i", headers={"X-Pid": token}, params={"q": q}, timeout=12)
    print(r2.text)
    input()