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

@app.route("/result/", methods=['POST', 'GET']) 
def res():
    print("Req skills: "+request.form['skills'])
    print("Req quAL: " + request.form['qual'])
    jobs_rank = ranked.rank(request.form['skills'].split(','), request.form['qual'].split(','))
    final = dict()
    for indx,i in enumerate(jobs_rank):
        if indx < 6: final[i]=desc[i]
        else: break
    return render_template('results.html', res=final)