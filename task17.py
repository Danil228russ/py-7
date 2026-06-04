import csv

def price_decreased():
    with open('prices.csv', 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            if int(row['old_price']) > int(row['new_price']):
                print(row['name'])

price_decreased()