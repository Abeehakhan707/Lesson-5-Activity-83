def multiply_one_iteration(N, M):
    result = 0
    for i in range(M):
        result += N
    return result


def multiply_n_iterations(N, M):
    result = 0
    for i in range(N):
        result += M
    return result


N = int(input("Enter N: "))
M = int(input("Enter M: "))

print("Multiplication using 1 iteration loop:", multiply_one_iteration(N, M))
print("Multiplication using N iterations:", multiply_n_iterations(N, M))
