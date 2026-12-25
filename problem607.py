from collections import Counter

def min_window(s, t):

    if not s or not t:
        return ""

    required = Counter(t)
    window = {}

    have = 0
    need = len(required)

    left = 0
    result = ""
    min_length = float("inf")

    for right in range(len(s)):

        ch = s[right]
        window[ch] = window.get(ch, 0) + 1

        if ch in required and window[ch] == required[ch]:
            have += 1

        while have == need:

            if right - left + 1 < min_length:
                min_length = right - left + 1
                result = s[left:right + 1]

            left_char = s[left]
            window[left_char] -= 1

            if left_char in required and window[left_char] < required[left_char]:
                have -= 1

            left += 1

    return result


s = input("Enter main string: ")
t = input("Enter target string: ")

print(min_window(s, t))