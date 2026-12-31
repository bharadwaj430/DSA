def length_of_longest_substring(s: str) -> int:
    last_seen = {}  # char -> most recent index
    left = 0
    max_length = 0

    for right, char in enumerate(s):
        # If char is a duplicate inside the current window, shrink from the left
        if char in last_seen and last_seen[char] >= left:
            left = last_seen[char] + 1

        # Record the latest index of the character
        last_seen[char] = right

        # Update the maximum window size found so far
        max_length = max(max_length, right - left + 1)

    return max_length


# Quick test
print(length_of_longest_substring("abcabcbb"))  # Output: 3
print(length_of_longest_substring("pwwkew"))    # Output: 3
print(length_of_longest_substring("bbbbb"))     # Output: 1