from flask import Flask,render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///user.db"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class users(db.Model):
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    f_name = db.Column(db.String(200), nullable=False)
    s_name = db.Column(db.String(200), nullable=False)
    role = db.Column(db.String(200))
    email = db.Column(db.String(200), nullable=False)

    def __repr__(self):
        return f"{self.id}-{self.f_name}-{self.s_name}-{self.role}-{self.email}"


@app.route('/register',methods=['POST'])
def register():
    first_name = request.form['first_name']
    second_name = request.form['second_name']
    role = request.form['role']
    email = request.form['email']

    new_user = users(f_name=first_name, s_name=second_name, role=role, email=email)
    db.session.add(new_user)
    db.session.commit()

    return redirect('/')

@app.route("/")
def home():
    user_list = users.query.all()
    return render_template("index.html", user_list = user_list)

@app.route("/viewList")
def view():
    user_list = users.query.all()
    return  render_template("viewList.html", user_list=user_list)

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)