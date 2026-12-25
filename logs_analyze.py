def analyze_logs(filename: str) -> tuple[set, dict]:
    """
    Читает файл с логами вида '[IP] [STATUS]',
    возвращает:
      - множество уникальных IP-адресов (всех)
      - словарь {IP: количество успешных запросов со статусом 200}
    """
    unique_ips = set()    # множество для уникальных IP
    success_count = {}    # словарь для подсчёта запросов со статусом 200

    try:
        with open(filename, 'r', encoding='utf-8') as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue

                parts = line.split()
                ip = parts[0].strip('[]')
                status = parts[1].strip('[]')

                # Добавляем IP в множество (автоматически убирает дубликаты)
                unique_ips.add(ip)

                # Считаем только успешные запросы
                if status == '200':
                    success_count[ip] = success_count.get(ip, 0) + 1
    except FileNotFoundError:
        print(f"Ошибка: файл '{filename}' не найден!")
        return set(), {}

    return unique_ips, success_count




unique_ips, success_count = analyze_logs("logs.txt")

if unique_ips:
    print("Уникальные IP-адреса:")
    print(unique_ips)
    print("\nЗапросы со статусом 200:")
    if success_count:
        for ip, count in success_count.items():
            print(f"  {ip}: {count}")
    else:
        print("(нет запросов со статусом 200)")