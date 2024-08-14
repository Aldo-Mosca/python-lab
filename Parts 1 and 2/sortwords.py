fname = input("Enter file name: ")
fh = open(fname)
lst = list()
for line in fh:
    tmplst = line.split()
    for word in tmplst:
        if word not in lst:
            lst.append(word)
lst.sort()
print(lst)
