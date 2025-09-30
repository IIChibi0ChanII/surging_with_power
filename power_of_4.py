def power_of_4_orNot(num):
    count = 0

    if (num & (~(num-1)) == num):
        while num>1:
            num >>= 1
            count+=1
        return True if(count%2 == 0) else False
    
num = int(input())
result = f"{num} is a power of 4" if(power_of_4_orNot(num)) else f"{num} is not the power of 4"
print(result)