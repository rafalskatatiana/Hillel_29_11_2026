import csv

# Читання CSV-файлу
with open('data.csv', newline='') as csv_file:
    csv_reader = csv.reader(csv_file)
    data = list(csv_reader)

# Списки для унікальних рядків і дублікатів
unique_data = []
duplicates = []

# Пошук дублікатів
for row in data:
    if row not in unique_data:
        unique_data.append(row)
    else:
        duplicates.append(row)

# Виведення знайдених дублікатів
if len(duplicates) > 0:
    print('Знайдені дублікати:')
    for row in duplicates:
        print(row)
else:
    print('Дублікатів немає')

# Запис результату в новий CSV-файл
with open('result_new.csv', 'w', newline='') as csv_file:
    writer = csv.writer(csv_file)
    writer.writerows(unique_data)

print('Кількість дублікатів:', len(duplicates))
print('Done! Файл result_new.csv створено.')




# Читання CSV-файлу
with open('data2.csv', newline='') as csv_file:
    csv_reader = csv.reader(csv_file)
    data = list(csv_reader)

# Списки для унікальних рядків і дублікатів
unique_data = []
duplicates = []

# Пошук дублікатів
for row in data:
    if row not in unique_data:
        unique_data.append(row)
    else:
        duplicates.append(row)

# Виведення знайдених дублікатів
if len(duplicates) > 0:
    print('Знайдені дублікати:')
    for row in duplicates:
        print(row)
else:
    print('Дублікатів немає')

# Запис результату в новий CSV-файл
with open('result2_new.csv', 'w', newline='') as csv_file:
    writer = csv.writer(csv_file)
    writer.writerows(unique_data)

print('Кількість дублікатів:', len(duplicates))
print('Done! Файл result2_new.csv створено.')

