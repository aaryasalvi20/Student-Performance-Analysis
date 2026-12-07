list = [53, 56, 38, 9, 23, 95, 12, 64, 48, 35, 19, 20, 80, 75, 61]
passed = []
failed = []

for i in list:
  if i > 50:
    passed.append(i)
  else:
    failed.append(i)

print("Passed list: ", passed)
print("Failed list: ", failed)