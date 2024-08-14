#########################################
# Lists have index like strings
#########################################
t = [9,41,12,3,74,15]
t[1:3]
t[:4]
t[3:]
t[:]	# 乁(🄌  ͜ʖ🄌 )ㄏ
#########################################
#
# build a list from scratch
#########################################
stuff = list()
stuff.append('book')
print(stuff)		# However, lists are mutable, strings are not
stuff.append('cookie')	# and lists can have a mixture of data types 
print(stuff)		# However, lists are mutable, strings are not
#########################################
#
# the 'in' 'not in' operators
#########################################
some = [1,9,21,10,16]
if 9 in some:
	print("9 belongs")
if 15 in some:
	print("15 belongs")
if 20 not in some:
	print("20 does not belong")
#########################################
#
# List are in order
#########################################
friends = ['Jose', 'Maria', 'Betty']
print(friends)
friends.sort()
print(friends)
#########################################
# 
# Built-ins for lists:
#########################################
nums = [3,41,12,9,74,15]
print(nums)
print("how many members",len(nums))
print("largest member", max(nums))
print("smallest number", min(nums))
print("Sum", sum(nums))
print("average", sum(nums)/len(nums))
#########################################
#
# Strings and Lists are best friends
#########################################
abc = "With three words"
stuff = abc.split()
print(stuff)
print(len(stuff))
print(stuff[0])
for wo in stuff:
	print(wo)
#########################################
#
# stripping automatically
#########################################
line = "a lot            of spaces"
etc = line.split()
print(etc)
#
#########################################
line = "first;second;third"
thing = line.split()
print(thing)
print(len(thing))
thing = line.split(';')
print(thing)
print(len(thing))
#########################################
#
# the double split pattern
#########################################
line = "From steve.urkel@paramount.com Sat Jan 5 09:14:16 2024"
words = line.split()
email = words[1]
pieces = email.split('@')
print(pieces[0])
print(pieces[1])
#########################################
#
# What can you do? dir() tells you
#
#########################################
print(dir(line))
print(dir(words))
