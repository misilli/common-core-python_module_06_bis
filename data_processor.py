import abc
import typing

class DataProcessor(abc.ABC):
    def __init__(self) -> None:
        self._data: list[str] = []
        self._rank: int = 0
    @abc.abstractmethod
    def validate(self, data: typing.Any) -> bool:
        pass
    @abc.abstractmethod
    def ingest(self, data: typing.Any) -> None:
        pass
    def output(self) -> tuple[int, str]:
        value = self._data.pop(0)
        rank = self._rank
        self._rank += 1
        return rank, value
    

class NumericProcessor(DataProcessor):
    def __init__(self) -> None:
        DataProcessor.__init__(self)
    def validate(self, data: typing.Any) -> bool:
        if isinstance(data, (int, float)):
            return True
        if isinstance(data, list):
            return all(isinstance(item, (int, float)) for item in data)
        return False

    def ingest(self, data: int | float | list[int | float]) -> None:
        if not self.validate(data):
            raise ValueError("Improper numeric data")
        if isinstance(data, list):
            self._data.extend(str(item) for item in data)
        else:
            self._data.append(str(data))
            
class TextProcessor(DataProcessor):
    def __init__(self) -> None:
        DataProcessor.__init__(self)

    def validate(self, data: typing.Any) -> bool:
        if isinstance(data, str):
            return True
        if isinstance(data, list):
            return all(isinstance(item, str) for item in data)
        return False

    def ingest(self, data: str | list[str]) -> None:
            if not self.validate(data):
                raise ValueError("Improper text data")
            if isinstance(data, list):
                self._data.extend(data)
            else:
                self._data.append(data)

def main() -> None:
    print("=== Code Nexus - Data Processor ===")
    print()

if __name__ == "__main__":
    main()