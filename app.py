from os import name
from flask import Flask,render_template
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = 'sqlite:///project.db'
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(20))
    role = db.Column(db.String(20))
    email = db.Column(db.String(50))

@app.route("/")
def home():
   
    return "<p>welcome to the battleground game</p>"
@app.route("/add")
def add():
    admin = User(name = "fardin", role="Admin",email="fardin@gmail.com")
    hr=User(name="Vikas",role="hr")
    manager=User(name="Aswad",role="manager")
    db.session.add(hr)
    db.session.add(manager)
    db.session.add(admin)
    db.session.commit()
    return "<p>data added</p>"
@app.route("/dlt")
def dlt():
    user = User.query.all()
    print(user)
    return "<p> delete this data </p>"
@app.route("/get")
def get():
    user = User.query.get(id="1")
    print(user)
    return "<p> delete this data </p>"
@app.route("/trm")
def trm():
    user = User(name="fardin", role="hr")
    db.session.add(user)
    db.session.commit()
    print( user.name)   
    return "user data add"
@app.route("/id")
def id():
    user = User.query.filter_by(id="1").first()
    user.name = "aa"
    db.session.commit()
    return f"<p> {user.name} </p>"
@app.route("/upd")
def upd():
    user = User.query.get(1)
    user.name = "aa"
    db.session.commit()
    return f"<p> update is done</p>"
@app.route("/delt")
def delt():
    user = User.query.get(2)
    db.session.delete(user)
    db.session.commit()
    return f"<p> {user.name} is removed with {user.id}</p>"



@app.route("/update/<email>")
def update(email):
    user = User.query.get(1)   
    user.email = email       
    db.session.commit()        

    return "User Updated"


@app.route("/delete<int:id>")
def delete():
    user = User.query.get(1)   
    db.session.delete(user)   
    db.session.commit()       
    return "User Deleted"

@app.route("/showall")
def show():
    users=User.query.all()
    return render_template("orm.html",users=users)
@app.route("/showf")
def showf():
    users=User.query.filter(User.email.like("%gmail.com")).all()
    return render_template("orm.html",users=users)
if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)


