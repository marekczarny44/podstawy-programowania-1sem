"""
napisz program analizujący listę procesów. pobierze N linii (PID, NAZWA, CPU%, MEM%)
wypisze:
- procesy zużywające > 80% CPU (podejrzane - mining? dos?)
- procesy zużywające > 50% pamięci
- znane podejrzane nazwy: cryptominer, keylogger, backdoor, rootkit

zapisz podejrzane procesy do pliku 'alert_procesy.txt'
"""

suspicious_names = ['cryptominer','keylogger','backdoor','rootkit']

n = int(input("Podaj ilość linii: "))
wejscie = []

for i in range(n):
    linia = input("Wprowadź linię w formacie (PID NAZWA CPU% MEM%): ")
    wejscie.append(linia)

f = open('alert_procesy.txt', 'w')

for proces in wejscie:
    parts = proces.split()
    pid = parts[0]
    name = parts[1]
    cpu = parts[2]
    mem = parts[3]
    if float(cpu) > 80:
        print(f"[ALERT CPU] PID {pid} {name}: {cpu}%")
        f.write(f"[ALERT CPU] PID {pid} {name}: {cpu}%")
    if float(mem) > 50:
        print(f"[ALERT MEM] PID {pid} {name}: {mem}%")
        f.write(f"[ALERT MEM] PID {pid} {name}: {mem}%")
    if name in suspicious_names:
        print(f"[ALERT MALWARE] PID {pid} {name}")



f.close()
