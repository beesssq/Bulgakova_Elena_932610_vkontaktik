import os

from neo4j import GraphDatabase

URI = "bolt://localhost:7687"
PASSWORD = os.getenv("NEO4J_PASSWORD", "password")


def get_driver():
    return GraphDatabase.driver(URI, auth=("neo4j", PASSWORD))


if __name__ == "__main__":
    with get_driver() as driver:
        driver.verify_connectivity()
        print("Подключение к Neo4j установлено")