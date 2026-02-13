def factorial_num(num):
    factorial = 1
    for i in range(1, num + 1):
        factorial *= i

    return factorial


print(
    (
        (2 * factorial_num(5) + 3 * factorial_num(8))
                        /
         (factorial_num(6) + factorial_num(4))
    )
)
