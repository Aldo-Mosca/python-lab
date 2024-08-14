import urllib.request, urllib.parse
import json, ssl

# Ignore SSL certificate errors
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE
serviceurl = 'https://py4e-data.dr-chuck.net/opengeo?'

while True:
    address = input("enter location: ")
    if len(address) < 1: break

    address = address.strip()
    parms = dict()
    parms['q'] = address

    url = serviceurl + urllib.parse.urlencode(parms)

    print("retrieving", url)
    uh = urllib.request.urlopen(url, context=ctx)
    data = uh.read().decode()
    # print('retrieved', len(data), 'characters (1st 20)->', data[0:19])

    try:
        js = json.loads(data)
    except:
        js = None

    if not js or 'features' not in js:
        print('---- download error ----')
        print(data)
        break

    if len(js['features']) == 0:
        print("object not found")
        print(data)
        break

    print("decoded \n", json.dumps(js, indent=4))
    lat = js['features'][0]['properties']['lat']
    lon = js['features'][0]['properties']['lon']
    print('lattitude', lat, 'longitude', lon)
    location = js['features'][0]['properties']['formatted']
    print('location:', js['features'][0]['properties']["city"], ",", 
          js['features'][0]['properties']["state"])