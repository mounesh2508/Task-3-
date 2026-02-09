pairs = [(1,2), (2,1), (3,4)]
result = list({tuple(sorted(p)) for p in pairs})
print(result)
