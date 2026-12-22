from db import get_driver
from queries import (get_common_friends, get_friends,
                     get_recommendations, get_second_level)


def show(rows):
    if not rows:
        print("Никого не найдено")
    for row in rows:
        print(f"{row['id']}: {row['name']}")


def main():
    with get_driver() as driver, driver.session() as session:
        while True:
            print("\n1 - друзья\n2 - общие друзья\n"
                  "3 - через одного знакомого\n4 - рекомендации\n0 - выход")
            choice = input("Выбор: ")

            if choice == "0":
                break
            if choice not in ("1", "2", "3", "4"):
                print("Нет такого пункта")
                continue

            try:
                person_id = int(input("id пользователя (1-30): "))

                if choice == "1":
                    show(get_friends(session, person_id))
                elif choice == "2":
                    second_id = int(input("id второго пользователя: "))
                    show(get_common_friends(session, person_id, second_id))
                elif choice == "3":
                    show(get_second_level(session, person_id))
                else:
                    limit = int(input("Сколько рекомендаций показать: "))
                    if limit < 1:
                        print("Число должно быть больше нуля")
                        continue
                    rows = get_recommendations(session, person_id, limit)
                    if not rows:
                        print("Никого не найдено")
                    for row in rows:
                        print(f"{row['id']}: {row['name']}, общих друзей: "
                              f"{row['common_count']} "
                              f"({', '.join(row['common_names'])})")
            except ValueError:
                print("Нужно ввести целое число")


if __name__ == "__main__":
    main()