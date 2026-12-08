from functools import cached_property
from types import MappingProxyType
import re

NORMALIZATION_PATTERN = re.compile(
    r"""
        ['’]{2,}                                # Consecutive apostrophes
        | (?<!\w)['’]|['’](?!\w)                # Apostrophes outside words
        | (?<!\d)[.,]|[.,](?!\d)                # Periods and commas outside numbers
        | [+-](?!(?<=\d)(?=\d)|(?<!\w)(?=\d))   # Invalid plus/minus signs
        | [^\w\s$€£¥'’.,+-]                     # Unsupported special characters
        | _                                     # Underscores
    """,
    re.VERBOSE
)

class TextAnalyzer:
    def __init__(self, text: str) -> None:
        self.__text = text
        self.__frequency = self.analyze_frequency()

    @property
    def text(self) -> str:
        return self.__text

    @cached_property
    def number_of_words(self) -> int:
        return sum(self.__frequency.values())

    @cached_property
    def distinct_words(self) -> tuple[str, ...]:
        return tuple(self.__frequency)

    @cached_property
    def unique_words(self) -> tuple[str, ...]:
        return tuple(word for word, count in self.__frequency.items() if count == 1)

    @cached_property
    def repeated_words(self) -> tuple[tuple[str, int], ...]:
        return tuple((word, count) for word, count in self.__frequency.items() if count > 1)

    @cached_property
    def most_frequent_words(self) -> tuple[tuple[str, int], ...]:
        most_frequent_words = []
        repetitions = 0
        for word in self.frequency.items():
            if most_frequent_words:
                if word[1] != repetitions:
                    break
                else:
                    most_frequent_words.append(word)
            else:
                most_frequent_words.append(word)
                repetitions = word[1]
        return tuple(most_frequent_words)

    @cached_property
    def average_length(self) -> float:
        total_length = 0

        if len(self.__frequency) == 0:
            return 0

        for word, weight in self.__frequency.items():
            total_length += len(word) * weight

        average = total_length / self.number_of_words
        
        return round(average, 2)

    @property
    def frequency(self) -> MappingProxyType[str, int]:
        return MappingProxyType(self.__frequency)

    def analyze_frequency(self) -> dict[str, int]:
        frequency = {}

        for word in re.sub(NORMALIZATION_PATTERN, " ", self.__text.lower()).split():
            word = word.strip("'’")
            if word:
                frequency[word] = frequency.get(word, 0) + 1

        return dict(sorted(frequency.items(), key=lambda item: item[1], reverse=True))