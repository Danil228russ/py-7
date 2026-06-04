import csv

def get_results(school, grade):
    results = []
    with open('rez.csv', 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            login = row.get('login')
            
            if not login:
                continue
                
            
            parts = login.split('-')
            if len(parts) >= 5:
                sch = parts[2]   
                gr = parts[3]    
                if sch == school and gr == grade:
                    name = row.get('user_name', '')
                    score_str = row.get('Score', '0')
                    
                    try:
                        score = int(score_str) if score_str else 0
                    except ValueError:
                        score = 0
                    results.append((name, score))
    
    if not results:
        print(f"Участники не найдены для школы {school}, класса {grade}")
        return
    
    
    results.sort(key=lambda x: x[0], reverse=True)  
    results.sort(key=lambda x: x[1], reverse=True) 
    
    for name, score in results:
        print(f"{name} {score}")


get_results("09", "11")