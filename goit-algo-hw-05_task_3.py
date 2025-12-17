import timeit
from pathlib import Path


def compute_lps(pattern):
    lps = [0] * len(pattern)
    length = 0
    i = 1

    while i < len(pattern):
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1

    return lps


def kmp_search(main_string, pattern):
    M = len(pattern)
    N = len(main_string)

    lps = compute_lps(pattern)

    i = j = 0

    while i < N:
        if pattern[j] == main_string[i]:
            i += 1
            j += 1
        elif j != 0:
            j = lps[j - 1]
        else:
            i += 1

        if j == M:
            return i - j

    return -1


def build_shift_table(pattern):
    """Створити таблицю зсувів для алгоритму Боєра-Мура."""
    table = {}
    length = len(pattern)

    for index, char in enumerate(pattern[:-1]):
        table[char] = length - index - 1

    table.setdefault(pattern[-1], length)
    return table


def boyer_moore_search(text, pattern):
    shift_table = build_shift_table(pattern)
    i = 0

    while i <= len(text) - len(pattern):
        j = len(pattern) - 1

        while j >= 0 and text[i + j] == pattern[j]:
            j -= 1

        if j < 0:
            return i

        i += shift_table.get(text[i + len(pattern) - 1], len(pattern))

    return -1


def polynomial_hash(s, base=256, modulus=101):
    """
    Повертає поліноміальний хеш рядка s.
    """
    n = len(s)
    hash_value = 0
    for i, char in enumerate(s):
        power_of_base = pow(base, n - i - 1) % modulus
        hash_value = (hash_value + ord(char) * power_of_base) % modulus
    return hash_value


def rabin_karp_search(main_string, substring):
    substring_length = len(substring)
    main_string_length = len(main_string)

    base = 256
    modulus = 101

    substring_hash = polynomial_hash(substring, base, modulus)
    current_slice_hash = polynomial_hash(main_string[:substring_length], base, modulus)

    h_multiplier = pow(base, substring_length - 1) % modulus

    for i in range(main_string_length - substring_length + 1):
        if substring_hash == current_slice_hash:
            if main_string[i:i + substring_length] == substring:
                return i

        if i < main_string_length - substring_length:
            current_slice_hash = (current_slice_hash - ord(main_string[i]) * h_multiplier) % modulus
            current_slice_hash = (current_slice_hash * base + ord(main_string[i + substring_length])) % modulus
            if current_slice_hash < 0:
                current_slice_hash += modulus

    return -1


def bench(func, text, pattern, repeat=7, number=300):
    timer = timeit.Timer(lambda: func(text, pattern))
    times = timer.repeat(repeat=repeat, number=number)
    return min(times) / number  # сек на 1 виклик


def main():
    text1 = Path("article_1.txt").read_text(encoding="cp1251", errors="ignore")
    text2 = Path("article_2.txt").read_text(encoding="utf-8", errors="ignore")

    pattern1_exists = "двійковий"
    pattern2_exists = "рекомендаційної системи"
    pattern_fake = "вигаданий_підрядок_12345"

    algs = [
        ("Boyer–Moore", boyer_moore_search),
        ("KMP", kmp_search),
        ("Rabin–Karp", rabin_karp_search),
    ]

    print("\n=== СТАТТЯ 1 ===")

    print(f"\nexists: '{pattern1_exists}'")
    best1 = None
    best1_time = None
    for name, fn in algs:
        idx = fn(text1, pattern1_exists)
        t = bench(fn, text1, pattern1_exists)
        print(f"  {name}: index={idx}, time={t:.6f} сек")
        if best1_time is None or t < best1_time:
            best1_time = t
            best1 = name
    print(f"Найшвидший для статті 1 (exists): {best1}")

    print(f"\nfake: '{pattern_fake}'")
    best1f = None
    best1f_time = None
    for name, fn in algs:
        idx = fn(text1, pattern_fake)
        t = bench(fn, text1, pattern_fake)
        print(f"  {name}: index={idx}, time={t:.6f} сек")
        if best1f_time is None or t < best1f_time:
            best1f_time = t
            best1f = name
    print(f"Найшвидший для статті 1 (fake): {best1f}")

    print("\n=== СТАТТЯ 2 ===")

    print(f"\nexists: '{pattern2_exists}'")
    best2 = None
    best2_time = None
    for name, fn in algs:
        idx = fn(text2, pattern2_exists)
        t = bench(fn, text2, pattern2_exists)
        print(f"  {name}: index={idx}, time={t:.6f} сек")
        if best2_time is None or t < best2_time:
            best2_time = t
            best2 = name
    print(f"Найшвидший для статті 2 (exists): {best2}")

    print(f"\nfake: '{pattern_fake}'")
    best2f = None
    best2f_time = None
    for name, fn in algs:
        idx = fn(text2, pattern_fake)
        t = bench(fn, text2, pattern_fake)
        print(f"  {name}: index={idx}, time={t:.6f} сек")
        if best2f_time is None or t < best2f_time:
            best2f_time = t
            best2f = name
    print(f"Найшвидший для статті 2 (fake): {best2f}")

   
if __name__ == "__main__":
    main()
