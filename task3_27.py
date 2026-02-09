list1 = list(map(int, input().split()))
list2 = list(map(int, input().split()))

if len(list1) != len(list2):
    print("Not a cyclic rotation")
elif list2 in [list1[i:] + list1[:i] for i in range(len(list1))]:
    print("Cyclic rotation")
else:
    print("Not a cyclic rotation")
