nums = list(map(int, input().split()))

if len(nums) != len(set(nums)):
    print("Duplicate found")
else:
    print("No duplicates")
