def sum_n(n):
        return n*(n+1)//2
print(sum_n(5))
def array_sum(arr):
    total = 0
    for num in arr:
        total += num
    return total
arr=[1, 2, 3, 4, 5]
print(array_sum(arr))
def summ(n):
    if n <= 0:
        return 0
    return n + summ(n-1)
print(summ(5))