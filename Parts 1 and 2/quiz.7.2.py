accumulator = 0.0
linecount = 0
# Use the file name mbox-short.txt as the file name
fname = input("Enter file name: ")
fh = open(fname)
for line in fh:
    if not line.startswith("X-DSPAM-Confidence:"):
        continue
    linecount += 1
    accumulator += float(line[19:])
print("Average spam confidence:", accumulator/linecount)

