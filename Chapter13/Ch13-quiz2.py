import urllib.request, urllib.parse
import json, ssl

# Ignore SSL certificate errors
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

url = input('Enter location: ')
if len(url) < 1 : 
    # url = 'http://py4e-data.dr-chuck.net/comments_42.json'
    url = 'http://py4e-data.dr-chuck.net/comments_2064470.json ' 

print('Retrieving', url)
uh = urllib.request.urlopen(url, context=ctx)
data = uh.read().decode()
# print('Retrieved',len(data),'characters')

try:
    js = json.loads(data)
except:
    js = None

if not js or 'comments' not in js:
    print('---- download error ----')
    print(data)
    quit()

if len(js['comments']) == 0:
    print("object not found")
    print(data)
    quit()

# print("decoded \n", json.dumps(js, indent=4))

accumulator = 0
nums = list()

for result in js['comments']:
    # Debug print the data :)
    # print(result.text)
    accumulator = accumulator + int(result['count'])

# print('Count:', len(nums))
print('Sum:', accumulator)