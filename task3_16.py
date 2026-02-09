num = input().strip()

digits_present = set(num)
all_digits = set('0123456789')

missing_digits = sorted(all_digits - digits_present)

print(missing_digits)
