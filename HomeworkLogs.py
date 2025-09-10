import re
from collections import Counter
import sys
from memory_profiler import profile
import cProfile

pattern = (
    r'(?P<IP>(\d{1,3}\.){3}\d{1,3})\s+-\s+-\s+\[(?P<TIMESTAMP>[^\]]*)\]\s+'
    r'"(?P<REQUEST>[^"]*)"\s+(?P<STATUS>\d+)\s+(?P<SIZE>\d+)\s+'
    r'"(?P<REFERRER>[^"]*)"\s+"(?P<USER_AGENT>[^"]*)"\s+(?P<PROCESS_TIME>\d+)'
)
regular = re.compile(pattern)

def parse_str(line):
    matches = re.search(pattern, line)
    if matches:
        ip = matches.group("IP")
        referrer = matches.group("REFERRER")
        return ip, referrer
    return None, None

def parse_file(file_name):
    ip_counter = Counter()
    referrer_counter = Counter()
    with open(file_name, 'r') as f:
        for line in f:
            ip, referrer = parse_str(line)
            if ip:
                ip_counter[ip] += 1
            if referrer:
                referrer_counter[referrer] += 1
    if sys.argv[2] == "-c":
        print("\nСамый активный клиент:")
        print(ip_counter.most_common(1)[0][0], "\n")
    if sys.argv[2] == "-r":
        print("\nСамый популярный ресурс:")
        print(referrer_counter.most_common(1)[0][0], "\n")

@profile
def main():
    profiler = cProfile.Profile()
    profiler.enable()
    if len(sys.argv) < 3:
        print("\nОшибка. Некорректное число аргументов\n")
        sys.exit(1)
    file_name = sys.argv[1]
    parse_file(file_name)

if __name__ == "__main__":
    main()
