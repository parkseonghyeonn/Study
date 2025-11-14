n = int(input())
arr = []
count_al=0
result = 0



for i in range(n):
    m = input().split()
    for k in range(len(m)):
        arr.append(m[k])
    for i in range(len(m)):
        i = arr[i]
        for j in range(1, len(m)):
            j = arr[j]
            if i != j:
                count_al+=1
        if count_al > len(m)-1:
            result += 1
print(result)

            