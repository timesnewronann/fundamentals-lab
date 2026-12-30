# Supplementary drill: sorted() and lambda
# Part A: predict-then-run (write the PREDICT line first, never change it after running).
# Part B: write your own key functions until every test passes.

# ===================== Part A: predict =====================

# A1. Plain sorted: numbers go smallest first
# PREDICT:
print("A1.", sorted([5, 2, 9, 1]))

# A2. sorted returns a NEW list. Does the original change?
nums = [3, 1, 2]
new = sorted(nums)
# PREDICT nums and new:
print("A2.", nums, new)

# A3. A key function: Python calls len() on each word and compares THOSE numbers
# PREDICT:
print("A3.", sorted(["kiwi", "fig", "banana"], key=len))

# A4. A lambda is just a one-line function with no name.
#     lambda x: -x   means the same as   def f(x): return -x
# PREDICT:
print("A4.", sorted([5, 2, 9, 1], key=lambda x: -x))

# A5. Tuples compare left to right: first items first, second items only on a tie
# PREDICT:
print("A5.", sorted([("b", 2), ("a", 9), ("b", 1)]))

# A6. Sort pairs by their SECOND item only
# PREDICT:
print("A6.", sorted([("b", 2), ("a", 9), ("c", 1)], key=lambda pair: pair[1]))

# A7. What the key function returns for one item (no sorting yet)
key = lambda pair: (-pair[1], pair[0])
# PREDICT:
print("A7.", key(("ronan", 5)))

# A8. reverse=True vs the minus sign: watch what happens to the tie
pairs = [("bo", 3), ("al", 3), ("cy", 1)]
# PREDICT both lines:
print("A8a.", sorted(pairs, key=lambda p: p[1], reverse=True))
print("A8b.", sorted(pairs, key=lambda p: (-p[1], p[0])))


# ===================== Part B: write the key =====================
# Each function is ONE return line using sorted(..., key=lambda ...).

def by_length(words):
    # Shortest word first.
    return None

def by_last_letter(words):
    # Alphabetical by each word's LAST letter. Hint: word[-1]
    return None

def oldest_first(people):
    # people is a list of (name, age) tuples. Oldest first.
    return None

def most_minutes_first(players):
    # players is a list of (name, minutes) tuples.
    # Most minutes first; ties alphabetical by name.
    return None

def minutes_key(player):
    # Same rule as most_minutes_first, but as a normal def instead of a lambda.
    # Return the key for ONE player tuple. Then sorted(players, key=minutes_key) works.
    return None


# ---------- Tests ----------
results = []

def check(label, got, expected):
    status = "PASS" if got == expected else "FAIL"
    results.append(status)
    print(f"{status}  {label}: got {got}, expected {expected}")

print()
check("by_length", by_length(["banana", "fig", "kiwi"]), ["fig", "kiwi", "banana"])
check("by_last_letter", by_last_letter(["cab", "dog", "bee"]), ["cab", "bee", "dog"])
check("oldest_first", oldest_first([("kai", 25), ("jo", 31), ("al", 19)]),
      [("jo", 31), ("kai", 25), ("al", 19)])
players = [("ronan", 28), ("andre", 34), ("marcus", 28), ("kai", 12)]
expected = [("andre", 34), ("marcus", 28), ("ronan", 28), ("kai", 12)]
check("most_minutes_first", most_minutes_first(players), expected)
check("minutes_key for one player", minutes_key(("ronan", 28)), (-28, "ronan"))
try:
    got = sorted(players, key=minutes_key)
except TypeError:
    got = "minutes_key not done yet"
check("sorted with minutes_key", got, expected)

print(f"\n{results.count('PASS')} of {len(results)} pass")
