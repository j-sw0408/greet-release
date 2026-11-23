import sys

from termcolor import colored


def greet(name: str) -> str:
    name = name.strip() or "world"
    return f"Hello, {name}!"


def main() -> int:
    name = sys.argv[1] if len(sys.argv) > 1 else ""
    print(colored(greet(name), "green"))
    return 0
