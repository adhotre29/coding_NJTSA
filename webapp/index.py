from flask import Flask
from flask import render_template, request
import backend.ranked as ranked

app = Flask(__name__)

@app.route("/")
def index():
    return render_template('index.html')

@app.route("/result/", methods=['POST', 'GET']) 
def res():
    print("Req skills: "+request.form['skills'])
    print("Req quAL: " + request.form['qual'])
    jobs_rank = ranked.rank(request.form['skills'].split(','), request.form['qual'].split(','))
    
    return render_template('results.html', res=jobs_rank)