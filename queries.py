def get_friends(session, person_id):
    result = session.run(
        """
        MATCH (:Person {id: $id})-[:FRIEND]-(friend:Person)
        RETURN friend.id AS id, friend.name AS name
        ORDER BY name, id
        """,
        id=person_id,
    )
    return [dict(record) for record in result]


def get_common_friends(session, first_id, second_id):
    result = session.run(
        """
        MATCH (:Person {id: $first_id})-[:FRIEND]-(common:Person)
              -[:FRIEND]-(:Person {id: $second_id})
        RETURN DISTINCT common.id AS id, common.name AS name
        ORDER BY name, id
        """,
        first_id=first_id,
        second_id=second_id,
    )
    return [dict(record) for record in result]


def get_second_level(session, person_id):
    result = session.run(
        """
        MATCH (me:Person {id: $id})-[:FRIEND]-(:Person)-[:FRIEND]-(other:Person)
        WHERE other <> me AND NOT (me)-[:FRIEND]-(other)
        RETURN DISTINCT other.id AS id, other.name AS name
        ORDER BY name, id
        """,
        id=person_id,
    )
    return [dict(record) for record in result]


def get_recommendations(session, person_id, limit=5):
    result = session.run(
        """
        MATCH (me:Person {id: $id})-[:FRIEND]-(common:Person)-[:FRIEND]-(other:Person)
        WHERE other <> me AND NOT (me)-[:FRIEND]-(other)
        WITH other, common
        ORDER BY common.name, common.id
        WITH other, collect(DISTINCT common.name) AS common_names
        RETURN other.id AS id,
               other.name AS name,
               size(common_names) AS common_count,
               common_names
        ORDER BY common_count DESC, name, id
        LIMIT $limit
        """,
        id=person_id,
        limit=limit,
    )
    return [dict(record) for record in result]