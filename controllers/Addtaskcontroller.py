# pyrefly: ignore [missing-import]
from flask import request,redirect
# pyrefly: ignore [missing-import]
from model import task,db

def createTak():
    title=request.form['title']
    if(title=='null')
      return "enter the titile"
    newtask=task(title=title)

    db.session.add(newtask)
    db.commit()
    return redirect("/")

