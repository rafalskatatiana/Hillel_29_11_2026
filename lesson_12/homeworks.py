# Оберіть від 3 3до 5 різних домашніх завдань
# перетворюєте їх у функції (якщо це потрібно)
# створіть в папці файл homeworks.py куди вставте ваші функції з дз
# та покрийте їх не менш ніж 10 тестами (це загальна к-сть на все ДЗ).
# імпорт та самі тести помістіть в окремому файлі - test_homeworks08.py
# На оцінку впливає як якість тестів так і розмір тестового покриття.
# Мінімум на 10 балів - 1 правильно задизайнений позитивний тест на функцію.

def calculate_tress(apple_tree):
    '''
    Обчіслює загальну кількість дерев у саду
    :param apple_tree: кількість яблунь
    :return: загальна кількість яблунь,груш та слив
    '''

    pear_tree = apple_tree + 5
    plum_tree = apple_tree - 2
    total_trees = apple_tree + pear_tree + plum_tree
    return total_trees


def calculate_pages(total_image, image_per_page):
    if total_image < 0:
        raise ValueError("Кількість фото не може бути від'ємною")

    if image_per_page <= 0:
        raise ValueError("Кількість фото на сторінці має бути більшою за 0")

    return (total_image + image_per_page - 1) // image_per_page



def get_string_value(input_list):
    '''''
    Повертає новий список, що містить лише рядки
    :param input_list: список єлементів різних типів
    :return: новий список, що містить тільки рядки
    '''
    result = [x for x in input_list if isinstance(x, str)] # проверяет является ли элемент строкой
    return result