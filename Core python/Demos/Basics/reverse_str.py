def reverse_string(s: str) -> str:
    """
    Return the reversed version of the input string.

    Example:
        >>> reverse_string("hello")
        'olleh'
    """
    # Using Python slicing which is fast and readable
    return s[::-1]

# Quick demo
if __name__ == "__main__":
    test = input("Enter a string to reverse: ")
    print("Reversed:", reverse_string(test))