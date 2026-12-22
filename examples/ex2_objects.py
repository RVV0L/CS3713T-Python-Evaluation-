# Semantics: call by sharing (object references), mutability, aliasing
def add_item(items, item):
    items.append(item)     # mutates the caller's list

def rebind(items):
    items = [0]            # rebinds the local name only

nums = [1, 2]
add_item(nums, 3)
rebind(nums)
print(nums)                # [1, 2, 3]

a = [1, 2, 3]
b = a                      # alias: two names, one object
b.append(4)
print(a, a is b)           # [1, 2, 3, 4] True
c = list(a)                # copy
print(a == c, a is c)      # True False

def bad_default(x, acc=[]):   # default evaluated ONCE at def time
    acc.append(x)
    return acc
print(bad_default(1), bad_default(2))  # [1, 2] [1, 2]
