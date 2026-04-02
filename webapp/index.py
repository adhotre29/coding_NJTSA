from flask import Flask
from flask import render_template, request
import backend.ranked as ranked
import json

app = Flask(__name__)

@app.route("/")
def intro():
    return render_template('intro.html')

@app.route("/quiz/")
def quiz():
    return render_template('quiz.html')

with open("descriptions.json", "r") as file:
    desc = json.load(file)
with open("pathways.json", "r") as file:
    pathw = json.load(file)
    
@app.route("/result/", methods=['POST', 'GET']) 
def res():
    print("Req skills: "+request.form['skills'])
    print("Req quAL: " + request.form['qual'])
    l1 = request.form['skills'].split(','); l2 = request.form['qual'].split(',')
    if(len(l1) >= 3 and len(l2) >= 3): 
        jobs_rank = ranked.rank(l1, l2)
        final = dict()
        for indx,i in enumerate(jobs_rank):
            if indx < 6: final[i]=desc[i]
            else: break
        return render_template('results.html', res=final, path=pathw)
    else: return render_template('results.html', res="hello", path="none")

@app.route("/info/")
def info():
    return render_template('info.html', inf=desc)