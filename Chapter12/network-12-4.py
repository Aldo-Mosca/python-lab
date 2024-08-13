import urllib.request, urllib.parse, urllib.error

counts = dict()
print("here's the web page contents")

fhand = urllib.request.urlopen('http://data.pr4e.org/romeo.txt')
for line in fhand:
    words = line.decode().split()
    for word in words:
        counts[word] = counts.get(word, 0) + 1
    print(line.decode().strip())

print("now for the word count....")
print(counts)
