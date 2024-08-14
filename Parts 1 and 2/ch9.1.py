#########################################
#
# List - Dictionaries - tuples
#
#########################################
#
# Lists - like arrays. Index is integer starting at 0. Use append() to add items
# 
queenlist = list()	# declare, then fill up
queenlist = ["A Day at the Races", "A Night at the Opera", "News of the World"]
print(queenlist[1])
#########################################
#
# Dictionaries - (aka "associative arrays") - 
#   dictionaries are like lists but they use -keys- instead of numbers
#	Insert values using a key. 
#	Retrieve them using a key
#
#########################################
avtemp = dict()
avtemp['summer'] = 90
avtemp['fall'] = 72
avtemp['winter'] = 41
avtemp['spring'] = 72
avtemp['summer'] += 4
print(avtemp)
#########################################
#
#	Dictionary Literals (constants) - use curly braces and have 
#		a list of key:value pairs
#
jj = { 'London Broil' : 7.99, 'Chuck' : 4.99, 'Tenderloin' : 11.99 }
print(jj)
oo = {}
print(oo)

