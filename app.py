
from flask import Flask,render_template,request
import re

app=Flask(__name__)

def parse(text):
    emails=re.findall(r'\S+@\S+',text)
    phones=re.findall(r'\d{10,}',text)
    return emails,phones

@app.route("/",methods=["GET","POST"])
def index():
    emails=None
    phones=None
    if request.method=="POST":
        text=request.form["resume"]
        emails,phones=parse(text)
    return render_template("index.html",emails=emails,phones=phones)

if __name__=="__main__":
    app.run()
