def is_armstrong_number(number):
    string = str(number)
    length = len(string)
    total = 0

    for digit in string:
        total = total + (int(digit) ** length)

    return total == number
