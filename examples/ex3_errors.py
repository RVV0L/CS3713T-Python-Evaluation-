# Reliability: exceptions, run-time type errors, unenforced hints
def parse_sum(a: str, b: str) -> int:
    return int(a) + int(b)     # may raise ValueError

for pair in [("10", "32"), ("10", "abc")]:
    try:
        result = parse_sum(*pair)
    except ValueError as e:
        print("error:", e)
    else:
        print("sum =", result)
    finally:
        print("checked", pair)

names = ["Basel", "Sara"]
try:
    names[5]
except IndexError as e:
    print("IndexError:", e)

def never_called():
    return 1 + "one"           # type error, but only found when run
print("program still started")
print(parse_sum(3, 4))         # hints say str, ints accepted anyway
print(2 ** 100)                # ints never overflow
