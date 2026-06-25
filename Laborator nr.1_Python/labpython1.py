# ===== 1. Приветствие пользователя =====
user_name = input("Enter your name: ")
print(f"Hi, {user_name}! Welcome!")


# ===== 2. Переменные разных типов =====
user_name = "Olya"          # строка
device_name = "Laptop"     # строка
device_age = 2             # неотрицательное число
is_under_warranty = True   # булево значение


# ===== 3. Вывод типов данных =====
print(type(user_name))
print(type(device_name))
print(type(device_age))
print(type(is_under_warranty))


# ===== 4. Работа со строками =====
lower_name = user_name.lower()
combined_string = f"{user_name}__{device_name}"
print(len(combined_string))


# ===== 5. Форматирование строки =====
print(f"{user_name} недавно приобрел {device_name}, которому всего {device_age} лет.")


# ===== 6. Проверка палиндрома =====
is_palindrome = device_name.lower() == device_name.lower()[::-1]
print(is_palindrome)


# ===== 7. Удаление лишних пробелов =====
our_text = "We     are located  on Pushkin      Street.   "
result = " ".join(our_text.split())
print(result)


# ===== 8. Маскировка номера карты =====
card = '5468350018455833'
result = '*' * (len(card) - 4) + card[-4:]
print(result)


# ===== 9. Работа со списком чисел =====
my_list = [1, 9, 0, 9, 10]
ten_index = my_list.index(10) if 10 in my_list else 0
nine_count = my_list.count(9)
print(ten_index, nine_count)

my_list = [11, 2, 0, 6]
ten_index = my_list.index(10) if 10 in my_list else 0
nine_count = my_list.count(9)
print(ten_index, nine_count)


# ===== 10. Списки: добавление, удаление, сортировка =====
names = ['Peter', 'Maria', 'Alexander', 'Olga']
names.extend(['Ann', 'Bob'])

dates = [1, 3, 5, 7, 9, 10, 12, 14, 16, 18]
del dates[1]   # второй
del dates[5]   # седьмой (после смещения)
del dates[-1]  # последний

items = ['Lamp', 'Table', 'Book', 'Pen', 'Notebook']
items.sort()

print(names)
print(dates)
print(items)


# ===== 11. Множества: доступные товары =====
catalog = {"Laptop", "Smartphone", "Headphones", "Camera", "Tablet"}
out_of_stock = {"Camera", "Tablet"}

available_items = catalog - out_of_stock
print(available_items)


# ===== 12. Удаление элемента из множества =====
my_set = {0, 10, 100}
to_delete = 0
my_set.discard(to_delete)
print(my_set)

my_set = {0, 10, 100}
to_delete = -2
my_set.discard(to_delete)
print(my_set)


# ===== 13. Работа с кортежами =====
product_info = ("John Doe", "Electronics Store", "Laptop", "15-inch", "Intel i7", "16GB RAM")

has_laptop = "Laptop" in product_info
seller_info = product_info[:2]
product_details = product_info[2:]

print(has_laptop)
print(seller_info)
print(product_details)


# ===== 14. Словарь и максимум расходов =====
customer = {
    "owner_name": "Maria",
    "expenses": [120, 200, 150, 300, 250]
}

summary = {
    "owner_name": customer["owner_name"],
    "max_expense": max(customer["expenses"])
}

print(summary)
