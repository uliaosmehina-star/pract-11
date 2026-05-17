import csv

with open("products.csv", 'r', encoding='utf-8') as file:
    reader = csv.reader(file)
    next(reader)
    total = 0
    print("нужно купить:")
    for row in reader:
        what = row[0]
        how_many = int(row[1])
        how_much = int(row[2])

        cost = how_many * how_much
        print(what, ' - ', str(how_many), ' шт. за ', str(how_much), ' руб. ')
        total = total + cost

print('Итоговая сумма: ', total, ' руб. ')