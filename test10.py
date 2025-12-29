def add_digits(num: int) -> int:

    while num >= 10:  
        num = sum(int(digit) for digit in str(num))
    return num

if __name__ == "main":
    assert add_digits(38) == 2
    assert add_digits(0) == 0
    assert add_digits(9) == 9
    assert add_digits(199) == 1

print(add_digits(199))