"""Task 2: palindrome checker with collections.deque."""

from collections import deque


def is_palindrome(text: str) -> bool:
    """Return True when text is a palindrome (ignoring case and spaces)."""
    normalized = "".join(char.lower() for char in text if not char.isspace())
    chars = deque(normalized)

    while len(chars) > 1:
        if chars.popleft() != chars.pop():
            return False

    return True


def main() -> None:
    user_input = input("Enter text for palindrome check: ")
    if is_palindrome(user_input):
        print("Yes, this is a palindrome.")
    else:
        print("No, this is not a palindrome.")


if __name__ == "__main__":
    main()
