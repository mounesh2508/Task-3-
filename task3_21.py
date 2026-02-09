nums = list(map(int, input().split()))

if not nums:
    print(0)
else:
    max_len = 1
    curr_len = 1

    for i in range(1, len(nums)):
        if nums[i] == nums[i - 1] + 1:
            curr_len += 1
        else:
            curr_len = 1
        max_len = max(max_len, curr_len)

    print(max_len)
