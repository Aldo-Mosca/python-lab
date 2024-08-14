name = input("Enter file:")
if len(name) < 1:
    name = "mbox-short.txt"
handle = open(name)

counts = dict()
scounter = None
ssender = None

for line in handle:
        if line.startswith("From "):
                bow = line.split()
                timestamp = bow[5]
                the_hour, the_m, the_s = timestamp.split(':')
                counts[the_hour] = counts.get(the_hour,0) + 1

for hour, amount in sorted(counts.items()):
        print(hour, amount)

