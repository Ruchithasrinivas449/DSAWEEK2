def reverse_string(text):
    return text[::-1]


def is_palindrome(text):
    """Check a palindrome while ignoring spaces, punctuation, and case."""
    cleaned = "".join(
        char.casefold() for char in text if char.isalnum()
    )
    return cleaned == cleaned[::-1]


def count_vowels_and_consonants(text):
    vowels = set("aeiou")
    vowel_count = 0
    consonant_count = 0

    for char in text.casefold():
        if char.isalpha():
            if char in vowels:
                vowel_count += 1
            else:
                consonant_count += 1

    return vowel_count, consonant_count


def character_frequency(text):
    """Count every character, including spaces and punctuation."""
    frequency = {}

    for char in text:
        frequency[char] = frequency.get(char, 0) + 1

    return frequency


def remove_duplicate_characters(text):
    """Keep the first occurrence of each character."""
    return "".join(dict.fromkeys(text))


if __name__ == "__main__":
    text = "Hello"

    print("Reversed:", reverse_string(text))
    print("Is palindrome:", is_palindrome("A man, a plan, a canal: Panama"))
    print("Vowels and consonants:", count_vowels_and_consonants(text))
    print("Character frequency:", character_frequency(text))
    print("Without duplicate characters:", remove_duplicate_characters("banana"))