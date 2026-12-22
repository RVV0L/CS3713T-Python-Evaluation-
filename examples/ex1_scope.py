# Semantics: dynamic typing, LEGB scoping, closures
x = "global"

def outer():
    x = "enclosing"
    def inner():
        nonlocal x          # rebind the enclosing x, not a new local
        x = "changed by inner"
    inner()
    return x

print(outer())             # changed by inner
print(x)                   # global (untouched)

value = 10                 # a name bound to an int
print(type(value).__name__, value)
value = "ten"              # same name, now bound to a str
print(type(value).__name__, value)
label = "positive" if value else "empty"   # conditional expression
print(label)
