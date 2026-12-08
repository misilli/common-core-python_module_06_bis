from typing import Any

from data_processor import (
    DataProcessor,
    LogProcessor,
    NumericProcessor,
    TextProcessor,
)


def get_name(class_name: str) -> str:
    if class_name == "NumericProcessor":
        return "Numeric Processor"
    if class_name == "TextProcessor":
        return "Text Processor"
    if class_name == "LogProcessor":
        return "Log Processor"
    return class_name


class DataStream:
    def __init__(self) -> None:
        self.processors: list[DataProcessor] = []
        self.totals: dict[int, int] = {}
        self.consumed: dict[int, int] = {}

    def register_processor(self, proc: DataProcessor) -> None:
        i = len(self.processors)
        self.processors.append(proc)
        self.totals[i] = 0
        self.consumed[i] = 0

    def process_stream(self, stream: list[Any]) -> None:
        for data in stream:
            for i, processor in enumerate(self.processors):
                if processor.validate(data):
                    processor.ingest(data)
                    if isinstance(data, list):
                        self.totals[i] += len(data)
                    else:
                        self.totals[i] += 1
                    break
            else:
                print("DataStream error - Can't process element "
                      f"in stream: {data}")

    def consume(self, index: int) -> tuple[int, str]:
        result = self.processors[index].output()
        self.consumed[index] += 1
        return result

    def print_processors_stats(self) -> None:
        print("== DataStream statistics ==")
        if not self.processors:
            print("No processor found, no data")
            return
        for i, proc in enumerate(self.processors):
            remaining = self.totals[i] - self.consumed[i]
            print(f"{get_name(type(proc).__name__)}: "
                  f"total {self.totals[i]} items processed, "
                  f"remaining {remaining} on processor")


def data_stream() -> None:
    print("=== Code Nexus - Data Stream ===")
    print()
    print("Initialize Data Stream...")
    stream = DataStream()
    stream.print_processors_stats()

    print()
    print("Registering Numeric Processor")
    stream.register_processor(NumericProcessor())

    batch: list[Any] = [
        "Hello world",
        [3.14, -1, 2.71],
        [{"log_level": "WARNING",
          "log_message": "Telnet access! Use ssh instead"},
         {"log_level": "INFO",
          "log_message": "User wil is connected"}],
        42,
        ["Hi", "five"],
    ]
    print()
    print(f"Send first batch of data on stream: {batch}")
    stream.process_stream(batch)
    stream.print_processors_stats()

    print()
    print("Registering other data processors")
    stream.register_processor(TextProcessor())
    stream.register_processor(LogProcessor())
    print("Send the same batch again")
    stream.process_stream(batch)
    stream.print_processors_stats()

    print()
    print("Consume some elements from the data processors: "
          "Numeric 3, Text 2, Log 1")
    for _ in range(3):
        stream.consume(0)
    for _ in range(2):
        stream.consume(1)
    stream.consume(2)
    stream.print_processors_stats()


if __name__ == "__main__":
    data_stream()
