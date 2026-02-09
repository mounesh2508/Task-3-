list1 = list(map(int, input().split()))
list2 = list(map(int, input().split()))
list3 = list(map(int, input().split()))

common_elements = set(list1) & set(list2) & set(list3)

print(list(common_elements))
