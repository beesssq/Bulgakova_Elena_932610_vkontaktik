import json

from db import get_driver


def create_constraints(session):
    session.run("""
        CREATE CONSTRAINT person_id_unique IF NOT EXISTS
        FOR (person:Person)
        REQUIRE person.id IS UNIQUE
    """).consume()


def save_person(session, person):
    session.run(
        """
        MERGE (p:Person {id: $id})
        SET p.name = $name, p.interests = $interests
        """,
        id=person["id"],
        name=person["name"],
        interests=person["interests"],
    ).consume()


def save_friendship(session, first_id, second_id):
    if first_id == second_id:
        raise ValueError("Пользователь не может дружить сам с собой")

    # меньший id всегда первый, поэтому А-Б и Б-А это одна связь
    left_id, right_id = sorted((first_id, second_id))

    record = session.run(
        """
        MATCH (left:Person {id: $left_id})
        MATCH (right:Person {id: $right_id})
        MERGE (left)-[f:FRIEND]->(right)
        RETURN f IS NOT NULL AS saved
        """,
        left_id=left_id,
        right_id=right_id,
    ).single()

    if record is None:
        raise ValueError("Один или оба пользователя не найдены")


def get_counts(session):
    people = session.run(
        "MATCH (p:Person) RETURN count(p) AS total"
    ).single()["total"]
    friendships = session.run(
        "MATCH ()-[f:FRIEND]->() RETURN count(f) AS total"
    ).single()["total"]
    return people, friendships


def main():
    with open("data.json", encoding="utf-8") as file:
        data = json.load(file)

    with get_driver() as driver, driver.session() as session:
        create_constraints(session)

        for person in data["people"]:
            save_person(session, person)

        for first_id, second_id in data["friendships"]:
            save_friendship(session, first_id, second_id)

        people, friendships = get_counts(session)
        print(f"Пользователей: {people}")
        print(f"Связей дружбы: {friendships}")


if __name__ == "__main__":
    main()