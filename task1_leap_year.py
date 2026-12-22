year_text = input("Введите год: ")
if not year_text.isdigit():
    print("Ошибка. год должен состоять только из цифр")
elif len(year_text)!=4:
    print("Ошибка. год должен быть четырехзначным")
else:
    year = int(year_text)
    if year % 400 == 0:
        print(f"Год високосный")
    elif year % 100 == 0:
        print(f"Год не високосный")
    elif year % 4 == 0:
        print(f"Год високосный")
    else:
        print(f"Год не високосный")

