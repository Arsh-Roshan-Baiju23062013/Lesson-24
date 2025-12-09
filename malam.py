numbers1=[2, 3, 6]
print("List 1: ", numbers1)
numbers2=[5, 6, 7]
print("List 2: ", numbers2)
result=map(lambda x, y: x+y, numbers1, numbers2)
print("Addition of the two lists")
print(list(result))

print("------------------------------------")

nums=[1, 2, 3, 4, 5]
print("The List: ", nums)
def sq(n):
    return n*n
square=list(map(sq, nums))
print("Square of numbers in list")
print(square)
