largest = None
smallest = None
while True:
    num = input("Enter a number: ")
    if num == "done":
        break
    try:
        inum = int(num)
    except:
        print('Invalid input')
        continue
    if largest is not None:
        if inum >= largest:
            largest = inum
    else:
        largest = inum
    if smallest is not None:
        if inum < smallest:
            smallest = inum
    else:
        smallest = inum

print("Maximum is", largest)
print("Minimum is", smallest)
