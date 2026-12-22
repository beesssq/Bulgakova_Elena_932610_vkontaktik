import json
import random
from itertools import combinations, product

FIRST_NAMES = ["Анна", "Елена", "Мария", "Ольга", "Дарья", "Полина", "Алина", "Софья"]
LAST_NAMES = ["Иванова", "Петрова", "Смирнова", "Кузнецова", "Попова", "Волкова"]
INTERESTS = ["музыка", "спорт", "кино", "книги", "игры", "путешествия", "рисование"]

PEOPLE_COUNT = 30
FRIENDSHIP_COUNT = 60

full_names = [f"{first} {last}" for first, last in product(FIRST_NAMES, LAST_NAMES)]
names = random.sample(full_names, PEOPLE_COUNT)

people = []
for person_id, name in enumerate(names, start=1):
    people.append({
        "id": person_id,
        "name": name,
        "interests": random.sample(INTERESTS, 3),
    })

# все возможные пары без повторов и без дружбы с собой
all_pairs = list(combinations(range(1, PEOPLE_COUNT + 1), 2))
friendships = random.sample(all_pairs, FRIENDSHIP_COUNT)

with open("data.json", "w", encoding="utf-8") as file:
    json.dump(
        {"people": people, "friendships": friendships},
        file,
        ensure_ascii=False,
        indent=2,
    )

print(f"Создано пользователей: {len(people)}, пар друзей: {len(friendships)}")