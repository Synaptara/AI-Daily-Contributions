import sys

def is_palindrome(s: str) -> bool:
    # Keep only alphanumeric characters, ignore case
    filtered = ''.join(ch.lower() for ch in s if ch.isalnum())
    return filtered == filtered[::-1]  # compare with its reverse

def main():
    # Read full input (including spaces) and strip trailing newlines
    text = sys.stdin.read().strip()
    print(is_palindrome(text))

if __name__ == "__main__":
    main()