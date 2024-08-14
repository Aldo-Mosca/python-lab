#########################################
#
# YA word counter to illustrate how dictionaries provide access
#########################################

counts = dict()
print("Enter line:")
line = input('')

words = line.split()

print('Words:', words)

print('Counting....')

for word in words:
	counts[word] = counts.get(word,0) + 1
print('1.--->', counts)

#########################################
# retrieving keys and values
#########################################
print("list(counts)",list(counts))
print("list(counts.keys())", list(counts.keys()))
print("list(counts.values())", list(counts.values()))
print("list(counts.items())", list(counts.items()))
##########################################################################
#
# two iteration variables....doggy!
#
##########################################################################
for key,value in counts.items():
	print(key,value)

##########################################################################
#
# print most frequent word
#
##########################################################################
mfwcount = None
mfword = None
for word, count in counts.items():
	if mfwcount is None or count > mfwcount:
		mfword = word
		mfwcount = count

print("most frequent word: <<", mfword, ">> appearing",mfwcount, "times")
