test_dictionary = {'codingal': 2, 'is': 2, 'best': 2, 'for': 2, 'coding': 1}
print("original dictionary : ", str(test_dictionary))

k = 2

ctr = 0
for key in test_dictionary:
    if test_dictionary[key] == k:
        ctr = ctr + 1

print(f"the total counter is {ctr}")