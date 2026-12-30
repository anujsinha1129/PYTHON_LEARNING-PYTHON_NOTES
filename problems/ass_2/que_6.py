def is_prime(n):
    if n < 2:
        return False

    for i in range(2, n):
        if n % i == 0:
            return False

    return True


def check(dic):
    result = {}

    for key, value in dic.items():

        if type(value)==list:
            prime_sum = sum(n for n in value if is_prime(n))
            result[key] = prime_sum

        elif type(value)==tuple:
            odd_numbers = [n for n in value if n % 2 != 0]

            product = 1
            for n in odd_numbers:
                product *= n

            result[key] = product

    return result


dic = {
    "A": [2, 3, 4, 5, 10],
    "B": (1, 2, 3, 4, 5),
    "C": [7, 8, 9],
    "D": (6, 7, 8)
}

print(check(dic))
