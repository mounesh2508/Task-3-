data = list(map(int, input().split()))
remove_list = list(map(int, input().split()))

result = [x for x in data if x not in remove_list]

print(result)
