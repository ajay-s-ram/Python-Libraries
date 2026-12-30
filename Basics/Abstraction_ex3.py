# Designing a Plugin System with Abstract Classes
# Combining Abstract Base Classes, Class Variables, and Method Enforcement to build a modular plugin architecture.

from abc import ABC, abstractmethod

class DatabaseConnector(ABC):
    
    @property
    @abstractmethod
    def connection_string(self):
        """Enforces a property in subclasses."""
        pass

    @abstractmethod
    def connect(self):
        pass

    @abstractmethod
    def execute_query(self, query: str):
        pass

class PostgresConnector(DatabaseConnector):
    def __init__(self, host, port, db):
        self._host = host
        self._port = port
        self._db = db

    @property
    def connection_string(self):
        return f"postgresql://{self._host}:{self._port}/{self._db}"

    def connect(self):
        print(f"Connecting to {self.connection_string}")
        return True

    def execute_query(self, query: str):
        return f"Executing '{query}' on Postgres database."

# Usage
db = PostgresConnector("localhost", 5432, "prod_db")
db.connect()
print(db.execute_query("SELECT * FROM users;"))