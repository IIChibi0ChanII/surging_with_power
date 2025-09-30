def power_of_2_orNot(num):
    if num == 0:
        return 0
    if(num & (~(num-1))) == num:
        return 1
    return 0
num = int(input())
result = f"{num} is a power of 2" if(power_of_2_orNot(num) == 1) else f"{num} is not the power of 2"
print(result)