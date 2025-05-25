def check_logic(x, y, z):
    if z:  # If z is true
        return x and y  # Both x and y must be true
    else:
        return True  # x and y can be true or false when z is false

# Test cases
print(check_logic(True, True, True))   # Output: True (x and y are true, z is true)
print(check_logic(True, False, True))  # Output: False (x and y must both be true if z is true)
print(check_logic(False, False, False))  # Output: True (z is false, x and y can be anything)
print(check_logic(True, False, False))  # Output: True (z is false, x and y can be anything)

if accepting_preferedOnly == True:
    accepting_longs  = True
    accepting_shorts = True
else:
    pass
