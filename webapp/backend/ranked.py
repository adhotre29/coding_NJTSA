import json
from operator import itemgetter

with open("backend/qual.json", "r") as file:
    qual = json.load(file)
with open("backend/skills.json", "r") as file:
    skills = json.load(file)

def rank(l1, l2):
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
    return d1