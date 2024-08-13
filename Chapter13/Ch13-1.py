# Parsing XML data 
#
import xml.etree.ElementTree as ET
data = '''
    <person> 
        <name>Chuck</name>
            <phone type="intl">+1 734 303 4456</phone>
            <email hide="yes" />
    </person>
'''

tree = ET.fromstring(data)
print('Name:', tree.find('name').text)
print('Attr:', tree.find('email').get('hide'))
print('phone:', tree.find('phone').get('type'), tree.find('phone').text)

input = '''
    <stuff>
        <users>
            <user x="2">
                <id>001</id>
                <name>Chuck</name>
            </user>
            <user x="7">
                <id>009</id>
                <name>Brent</name>
            </user>
            <user x="3">
                <id>007</id>
                <name>James</name>
            </user>
        </users>
    </stuff>
'''
print("=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-")
stuff = ET.fromstring(input)
lst = stuff.findall("users/user")
print(len(lst), "users")
for item in lst:
    print("-----")
    print("Name:", item.find('name').text)
    print("id:", item.find('id').text)
    print('attribute:', item.get("x"))

print("---the end---")