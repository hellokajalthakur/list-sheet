#lsit sum of elements 
# A= [1 , 2 ,3, 4, 5]
# r=0
# for num in A:
#     r += num
# print ("output:",r)    
#array
# A=[ 1, 2, 3, 2, 1]
# B=3
# arr=[]
# for i in A:
#     arr.append(i + B)
# print("output:", arr)  
arr = list(map(int, input().split()))
max=arr[0]
min=arr[0]
for i in range(0,len(arr)):
    if arr[i]> max:
        max=arr[i]
    if arr[i]<min:
        min=arr[i]
        
print(max)
print(min)
    


