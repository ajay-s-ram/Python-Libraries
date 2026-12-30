# Enforcing Multiple Abstract Methods
# Designing a framework blueprint where concrete subclasses implement varying components.

from abc import ABC, abstractmethod

class DataExporter(ABC):
    @abstractmethod
    def fetch_data(self):
        pass

    @abstractmethod
    def format_output(self, data):
        pass

    # Template method combining the abstract steps
    def export(self):
        raw_data = self.fetch_data()
        formatted = self.format_output(raw_data)
        return f"Exporting Result:\n{formatted}"

class CSVExporter(DataExporter):
    def fetch_data(self):
        return ["Alice", "Bob", "Charlie"]

    def format_output(self, data):
        return ",".join(data)

# Usage
exporter = CSVExporter()
print(exporter.export())