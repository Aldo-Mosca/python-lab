#########################################
#
# Counting with Dictionaries
#
#########################################
ccc = dict()
ccc['csev'] = 1
ccc['cwen'] = 1
print(ccc)
ccc['cwen'] += 1
print(ccc)
#########################################
#
# When we encounter a new name, add entry, 
#   Otherwise, increment value by 1 for that key
#
#########################################
counts = dict()
names = ['csev', 'cwen', 'zqian', 'cwen']
for name in names:
	if name not in counts:
		counts[name] = 1
	else:
		counts[name] += 1
print("1-->", counts)

#########################################
#
# Simplified pattern using .get() 
#   and providing a default value of 0
#
#########################################
gcount = dict()
names = ['csev', 'cwen', 'zqian', 'cwen']
for name in names:
	gcount[name] = gcount.get(name,0) + 1
print("2-->", gcount)

