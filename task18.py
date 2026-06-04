import csv

def get_results(school, grade):
    results = []
    with open('rez.csv', 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            login = row.get('login')
            # Пропускаем пустые логины
            if not login:
                continue
                
            # формат: sh-kaluga16-XX-YY-Z
            parts = login.split('-')
            if len(parts) >= 5:
                sch = parts[2]   # XX
                gr = parts[3]    # YY
                if sch == school and gr == grade:
                    name = row.get('user_name', '')
                    score_str = row.get('Score', '0')
                    # Преобразуем балл в число, если пусто - 0
                    try:
                        score = int(score_str) if score_str else 0
                    except ValueError:
                        score = 0
                    results.append((name, score))
    
    if not results:
        print(f"Участники не найдены для школы {school}, класса {grade}")
        return
    
    # Сортировка: по убыванию балла, при равных - по имени в обратном алфавитном порядке
    results.sort(key=lambda x: x[0], reverse=True)  # сначала обратный алфавит
    results.sort(key=lambda x: x[1], reverse=True)  # потом по баллу (стабильная сортировка)
    
    for name, score in results:
        print(f"{name} {score}")

# Запуск для школы 09, класса 11
get_results("09", "11")