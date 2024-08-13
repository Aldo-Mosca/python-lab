import re

fd = open("regex_sum_2064465.txt")

buffer = fd.read()

the_numbers = re.findall(f"([0-9]+)", buffer)
print(the_numbers)

accumulator = 0
for iter in the_numbers:
    accumulator = accumulator + int(iter)

print(accumulator)