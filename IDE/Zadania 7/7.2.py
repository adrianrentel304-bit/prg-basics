arr = [1,2,3,4,5]
arr[0] = arr[0] - 1
arr[len(arr)-1]=+ 4
arr[(len(arr)-1)//2]=arr[(len(arr)-1)//2]*2
i=0

while i < len(arr):
    print(arr[i])
    i=i+1
    