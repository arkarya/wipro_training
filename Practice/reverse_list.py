Input = [1,2,3,4,5]
length = len(Input)
for i in range(length):
    if i <= (length // 2) - 1 :
        temp = Input[i]
        Input[i] = Input[length-i-1]
        Input[length-i-1] = temp
    else:
        break

print(Input)