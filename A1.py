def prints(n):
    if n <= 0:
        return
    print("Codingal")
    prints(n//2)
    prints(n//2)
prints(8)    

# T(n) = T(n/2) + T(n/2) + O(1) when n > 0
# T(n) = O(1) when n <= 0
# The recurrence tree for T(n)=T(n/2)+T(n/2)+O(1) 