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
        self.text = text
        self.__frequency = self.analyze_frequency()

    @property
    def number_of_words(self) -> int:
        return sum(self.__frequency.values())

    @property
    def distinct_words(self) -> list[str]:
        return [word[0] for word in self.__frequency.items()]

    @property
    def unique_words(self) -> list[str]:
        return [word for word, count in self.__frequency.items() if count == 1]

    @property
    def repeated_words(self) -> list[tuple[str, int]]:
        return [(word, count) for word, count in self.__frequency.items() if count > 1]

    @property
    def most_frequent_words(self) -> list[tuple[str, int]]:
        most_frequent_words = []
        repetitions = 0
        for word in sorted(self.repeated_words, key=lambda x: x[1], reverse=True):
            if most_frequent_words:
                if word[1] != repetitions:
                    break
                else:
                    most_frequent_words.append(word)
            else:
                most_frequent_words.append(word)
                repetitions = word[1]
        return most_frequent_words

    @property
    def average_length(self) -> float:
        total_length = 0

        if len(self.__frequency) == 0:
            return 0

        for word, weight in self.__frequency.items():
            total_length += len(word) * weight

        total_length = total_length / self.number_of_words
        
        return round(total_length, 2)

    @property
    def frequency(self) -> dict[str, int]:
        return dict(sorted(self.__frequency.items(), key=lambda item: item[1], reverse=True))

    def analyze_frequency(self) -> dict[str, int]:
        frequency = {}

        for word in re.sub(NORMALIZATION_PATTERN, " ", self.text.lower()).split():
            word = word.strip("'’")
            if word:
                frequency[word] = frequency.get(word, 0) + 1

        return frequency