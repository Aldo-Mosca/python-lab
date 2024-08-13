##########################################################################
#   - Aldo (amosca@apple.com)
##########################################################################
import urllib.request, urllib.parse, urllib.error
url = input("url please:")

# fhand = urllib.request.urlopen('http://data.pr4e.org/romeo.txt')
fhand = urllib.request.urlopen(url)

print("START")
for line in fhand:
    print(line.decode().strip())
print("END")