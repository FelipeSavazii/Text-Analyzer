# Text Analyzer

A Python text analysis tool with a CLI and reusable analysis class.

- Total number of words.
- Distinct words.
- Unique words.
- Repeated words.
- Most frequent words.
- Average word length.
- Frequency of every word, sorted from highest to lowest.

## Requirements

- Python 3.10+
- No external dependencies

## Installation

```bash
git clone https://github.com/FelipeSavazii/Text-Analyzer
cd text-analyzer
```

## Usage

### CLI

The program accepts text directly or reads it from a `.txt` file.

**Examples:**

```bash
python main.py "Hello world"
python main.py -f example.txt
```

To select specific analyses, use `-o` or `--option`:

```bash
python main.py "Hello world" -o number_of_words
python main.py -f examples/text.txt -o frequency
```

Use `--help` to see all available arguments and options.

### Python API


```py
from analyzer import TextAnalyzer

text = "Do you like Python? I like Python!"

analyzer = TextAnalyzer(text)

analyzer.show_analysis()
```

```console
Analyzed text: "Do you like Python? I like Python!"

- Number of words: 7
- Distinct words: do you like python i
- Unique words: do you i
- Repeated words: like python
- Most frequent words: like python
- Average length: 3.71
- Frequency:
 • like: 2
 • python: 2
```

```py
from analyzer import TextAnalyzer

text = "Do you like Python? I like Python!"

analyzer = TextAnalyzer(text)

print(analyzer.number_of_words)
print(analyzer.unique_words)
print(analyzer.average_length)
```

```console
7
['do', 'you', 'i']
3.71
```

## Testing

Run the test suite using:

```bash
python -m unittest discover -s tests
```

## Text normalization

Before analyzing the text, the analyzer applies normalization rules to ensure consistent word identification.

- **Case normalization:** All text is converted to lowercase.
- **Punctuation:** Punctuation marks are generally treated as word separators. Periods and commas between digits are preserved.
- **Apostrophes:** Internal straight (`'`) and curly (`’`) apostrophes are preserved, while apostrophes outside words are removed.
- **Hyphens and dashes:** Generally treated as word separators. Hyphens used in supported numeric formats, such as dates and negative numbers, are preserved.
- **Numbers:** Integers, negative numbers, decimal numbers, and numbers with thousands separators are supported. The analyzer does not validate numeric formats.
- **Currency symbols:** `$`, `€`, `£`, and `¥` are preserved.
- **Special characters:** Unicode letters, including accented characters, are supported. Other unsupported special characters are treated as separators.
- **Whitespace:** Consecutive whitespace characters are collapsed, and leading and trailing whitespace is removed.

**Normalization examples:**

| Input | Normalized words |
|---|---|
| `Don't stop!` | `don't`, `stop` |
| `mother-in-law` | `mother`, `in`, `law` |
| `-42 and 3.14` | `-42`, `and`, `3.14` |
| `Olá, mundo!` | `olá`, `mundo` |
| `hello_world` | `hello`, `world` |
| `R$ 20,50` | `r$`, `20,50` |

## Project structure

```tree
text-analyzer/
│
├── examples/
│   └── text.txt
├── tests/
│   └── test_normalization.py
├── analyzer.py
├── cli.py
├── main.py
├── README.md
├── LICENSE
└── .gitignore
```
