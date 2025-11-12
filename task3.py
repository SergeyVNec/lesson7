def char_count(s):
    """
        Count including characters in a string.\n
        Make all characters lowercase and ignore spaces.\n 
        Return a dictionary with characters as keys and their counts as values.
    """
    s = s.lower()         # не учитывать регистр
    s = s.replace(" ", "")
    d = {}
    for ch in s:
        d[ch] = d.get(ch, 0) + 1
    return d

print(char_count("hello world"))