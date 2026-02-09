config = eval(input())      
required_keys = set(input().split())

config_keys = set(config.keys())

missing_keys = required_keys - config_keys
extra_keys = config_keys - required_keys

print("Missing keys:", missing_keys)
print("Extra keys:", extra_keys)
