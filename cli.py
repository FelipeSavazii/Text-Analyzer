import argparse
import sys
from analyzer import TextAnalyzer

RESULT_TEMPLATES = {
    "number_of_words": "Number of words: {value}",
    "distinct_words": "Distinct word{plural}: {join}",
    "unique_words": "Unique word{plural}: {join}",
    "repeated_words": "Repeated word{plural}: {join}",
    "most_frequent_words": "Most frequent word{plural}: {join}",
    "average_length": "Average length: {value}",
    "frequency": "Frequency: {frequency}"
}

def parse_arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="A tool to analyze text."
    )

    text_receiver = parser.add_mutually_exclusive_group(required=True)

    text_receiver.add_argument(
        "text",
        nargs="?",
        help="Text to be analyzed."
    )

    text_receiver.add_argument(
        "-f", "--file",
        help="Path to a .txt file."
    )

    parser.add_argument(
        "-o", "--option",
        nargs="+",
        choices=list(RESULT_TEMPLATES.keys()),
        help=f"One or more options to be analyzed: {', '.join(list(RESULT_TEMPLATES.keys())[:-1])} or {list(RESULT_TEMPLATES.keys())[-1]}."
    )

    args = parser.parse_args()

    return args

def get_text(args: argparse.Namespace) -> str:
    if args.file is not None:
        with open(args.file, "r", encoding="utf-8") as f:
            text = f.read()
    elif args.text is not None:
        text = args.text
    else:
        text = ""

    return text

def format_result(opt: str, result: int | float | tuple[str, ...] | tuple[tuple[str, int], ...] | dict[str, int]) -> str:
    formatted_result = RESULT_TEMPLATES[opt]
    formatted_content = {}

    if "{value}" in formatted_result:
        formatted_content["value"] = result
    if "{plural}" in formatted_result and "{join}" in formatted_result:
        if result:
            formatted_content["plural"] = "s" if len(result) != 1 else ""
            formatted_content["join"] = " ".join(result) if isinstance(result[0], str) else " ".join(word[0] for word in result)
        else:
            formatted_content["plural"] = ""
            formatted_content["join"] = "-"
    if "{frequency}" in formatted_result:
        formatted_content["frequency"] = "".join(f"\n • {word}: {count}" for word, count in result.items()) if result else "No words found"

    return formatted_result.format_map(formatted_content)

def display_results(analyzer: TextAnalyzer, option: list[str] | None) -> None:
    print(f'Analyzed text: "{analyzer.text}"\n')

    if option:
        options = option
    else:
        options = list(RESULT_TEMPLATES.keys())

    for opt in options:
        result = getattr(analyzer, opt)
        print(format_result(opt, result))

def run_cli() -> int:
    try:
        args = parse_arguments()
        text = get_text(args)
        analyzer = TextAnalyzer(text)
        display_results(analyzer, args.option)
        return 0
    except FileNotFoundError:
        print("Error: The specified file could not be found.", file=sys.stderr)
        return 1
    except PermissionError:
        print("Error: Permission denied. Unable to read the specified file.", file=sys.stderr)
        return 1
    except UnicodeDecodeError:
        print("Error: Unable to decode the file. Please make sure it is UTF-8 encoded.", file=sys.stderr)
        return 1
    except Exception as e:
        print(f"Error: An unknown error occurred. Complete error: {e}", file=sys.stderr)
        return 1