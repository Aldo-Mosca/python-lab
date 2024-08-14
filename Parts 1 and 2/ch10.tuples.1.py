##########################################################################
#
#   Tuples are like lists
#      except that tuples are immutable. Do not assign 
#      values after declaration. They're useful for temporary items and
#      they're more efficient in managing storage than lists or dicts
#
##########################################################################
x = ('Glenn', 'Tom', 'Dick', 'Harry')
y = (1,9,6,7,8,2)
print("x[2]", x[2])
print("x: ", x)
print("y: ", y)
print("max(y)", max(y))

for i in y:
	print(i)

# tuples can be on the lhs of an assignment statement
(x, y) = (4, 'pedro')
print(y)
(a,b) = (99,98)
print(a)

# you may use comparison operators on tuples
print((0,1,2) < (5,1,2))
print((0,1,200000) < (0,3,4))
print(('Jones', 'Sally') < ('Jones', 'Sam'))

##########################################################################
# 
# sort() sorts a tuple by key/ Returns a sorted sequence
#   ¯\_(ツ)_/¯, you say....dicts arent sortable, tuples are. so there
#
##########################################################################
d = {'a':10, 'c':22, 'b':1}
print(d.items())
print(sorted(d.items()))

# better
d = {'b':1, 'c':22, 'a':10}
t = sorted(d.items())
print("t:",t)
for k,v in sorted(d.items()):	# Sort dictionary in key order
	print(k,v)

# to sort by value, create a list of tuples with the form (value, key) 
#   and then we can sort by value
c = {'a':10, 'b':1, 'c':22}
print("Starting dict:", c)
tmp = list()
for k,v in c.items():
	tmp.append( (v,k) )	# turned it around

print("tmp:", tmp)
tmp = sorted(tmp, reverse=True)
print("tmp sorted by value:", tmp)

##########################################################################
# A "list comprehension" allows you to collapse the loop above 
#   into the following single-line statement:
#
#  c = {'a':10, 'b':1, 'c':22}
#  print( sorted( [ (v,k) for k,v in c.items() ] ) )
#
##########################################################################
