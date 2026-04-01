from random import randint
from operator import itemgetter
import json

with open("qual.json", "r") as file:
    qual = json.load(file)
with open("skills.json", "r") as file:
    skills = json.load(file)

# Creates two non-duplicate lists based on quals and skills
s = []
for x in qual:
    for i in qual[x]:
        if i not in s: s.append(i)

s1 = []
for x in skills:
    for i in skills[x]:
        if i not in s1: s1.append(i)
print(s)
for i in s:
    print('<div class="col"><button type=button class="btn btn-primary" onclick=\'change_data(this, 0,"'+i+'")\'>'+i+'</button></div>')
#for i in s1:
#    print('<div class="col"><button type=button class="btn btn-primary" onclick=\'change_data(1,"'+i+'")\'>'+i+'</button></div>')
# Generate random fake "user inputs", can be discarded once user input is working
l1 = []
l2 = []
while len(l1) < randint(5,15):
    val = s[randint(0, len(s)-1)]
    if val not in l1:
        l1.append(val)
while len(l2) < randint(5,15):
    val = s1[randint(0, len(s1)-1)]
    if val not in l2:
        l2.append(val)

# Calculation algorithm
scores = dict()
for i in l1:
    for z in qual:
        if i in qual[z]:
            if z in scores: scores[z]+=1
            else: scores[z] = 1
                
for i in l2:
    for z in skills:
        if i in skills[z]:
            if z in scores: scores[z]+=1
            else: scores[z] = 1

d1 = dict(sorted(scores.items(), key=itemgetter(1), reverse=True))

for indx,i in enumerate(d1):
    if indx < 6: print(i)
    else: break