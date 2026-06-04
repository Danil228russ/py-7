def process_numbers():
    with open('input.txt', 'r', encoding='utf-8') as f:
        text = f.read()
    
    # Разбиваем по пробельным символам и преобразуем в int
    nums = list(map(int, text.split()))
    
    total = len(nums)
    pos = sum(1 for x in nums if x > 0)
    neg = sum(1 for x in nums if x < 0)
    zero = sum(1 for x in nums if x == 0)
    
    with open('output.txt', 'w', encoding='utf-8') as f:
        f.write(f"{total}\n")
        parts = []
        if pos:
            parts.extend(["1", str(pos)])
        if neg:
            parts.extend(["-1", str(neg)])
        if zero:
            parts.extend(["0", str(zero)])
        f.write(" ".join(parts))

process_numbers()