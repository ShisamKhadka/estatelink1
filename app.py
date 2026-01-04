# from flask import Flask,render_template,request,redirect
# from flask_sqlalchemy import SQLAlchemy
# from  sqlalchemy import text
# from pymysql.err import OperationalError
# # from sqlalchemy.exc import OperationalError 
# app=Flask (__name__)

# app.config['SQLALCHEMY_DATABASE_URI'] ='mysql+pymysql://root:@localhost/flashdb'
# app.config['SQLALCHEMY_TRACK_MODIFICATIONS']=False

# db = SQLAlchemy(app)


# # @app.route('/')
# # def check_connection():
# #     try:
# #         db.session.execute(text("SELECT * from users"))
# #         return "Connection to mysql database successful"
# #     except OperationalError as e:
# #         return f"Connection failed: {str(e)}"

# class Users(db.Model):
#     __tablename__="users"
#     ID=db.Column(db.Integer,primary_key=True)
#     username=db.Column(db.String(100))
#     password=db.Column(db.String(100))
#     email=db.Column(db.String(200))
    
    
    
# @app.route('/')
# def user_register():
#     return render_template('register.html')

# @app.route('/register',methods=['POST'])
# def register_user():
#     username=request.form['username']
#     password=request.form['password']
#     email=request.form['email']
    
#     new_user= Users(username=username,email=email,password=password)    
#     db.session.add(new_user)
#     db.session.commit()
#     return "Data inserted."
    
# @app.route('/listuser')
# def list_user():
#     users=Users.query.first()
#     return f"username:{users.username}"

# @app.route('/listalluser')
# def all_user():
#     users=Users.query.all()
#     return render_template("users.html",users=users)

# @app.route('/delete')
# def delete(id):
#     return redirect("/listalluser")

# @app.route('/updateuser/<int:id>')
# def updateuser(id):
#     user=Users.query.get(id)
#     return render_template('updateuser.html',user=user)

# @app.route('/update/<int:id>',methods=["POST"])
# def update(id):
#     user=Users.query.get(id)
#     user.username=request.form['username']
#     user.email=request.form['email']
#     user.password=request.form['password']
#     db.session.add(user)
#     db.session.commit()
#     return redirect('/listuser')

# @app.route('/deleteuser/<int:id>')
# def deleteuser(id):
#     user=Users.query.get(id)
#     if user:
#         db.session.delete(user)
#         db.session.commit()
#         return redirect('/listalluser')

# if __name__=="__main__":
#     app.run(debug=True)
















from flask import Flask, render_template, request, redirect, url_for, flash ,session 
from flask_sqlalchemy import SQLAlchemy
from  sqlalchemy import text
from pymysql.err import OperationalError


app = Flask(__name__)
app.secret_key = "secret123"

# Database config
app.config["SQLALCHEMY_DATABASE_URI"] = 'mysql+pymysql://root:@localhost/user'
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

# User model
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(150), nullable=False, unique=True)
    email = db.Column(db.String(150), nullable=False, unique=True)
    password = db.Column(db.String(150), nullable=False)

@app.route("/", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        username = request.form.get("username")
        email = request.form.get("email")
        password = request.form.get("password")
        confirm_password = request.form.get("confirm_password")

        if password != confirm_password:
            flash("Passwords do not match!", "danger")
            return redirect(url_for("signup"))

        # Save user
        new_user = User(username=username, email=email, password=password)
        try:
            db.session.add(new_user)
            db.session.commit()
            flash("Signup successful!", "success")
            return redirect(url_for("signup"))
        except Exception as e:
            db.session.rollback()
            flash(f"Error signing up: {str(e)}", "danger")
            return redirect(url_for("signup"))

    return render_template("signup.html")



@app.route('/')
def home():
    return redirect(url_for('login'))


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        remember = request.form.get('remember')

        # Dummy authentication (replace with DB check)
        if email == "test@example.com" and password == "1234":
            session['user'] = email
            flash("Login Successful!", "success")
            return redirect(url_for('dashboard'))
        else:
            flash("Invalid Credentials!", "danger")

    return render_template('login.html')


@app.route('/dashboard')
def dashboard():
    if 'user' not in session:
        flash("Please login first!", "warning")
        return redirect(url_for('login'))
    return f"Welcome {session['user']}! <br><a href='/logout'>Logout</a>"


@app.route('/logout')
def logout():
    session.pop('user', None)
    flash("Logged out successfully.", "info")
    return redirect(url_for('login'))



# @app.route("/")
# def home():
#     return redirect(url_for("contact"))

@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        first_name = request.form.get("first_name")
        last_name = request.form.get("last_name")
        email = request.form.get("email")
        message = request.form.get("message")

        flash(f"Thank you {first_name}, your message has been received!", "success")
        return redirect(url_for("contact"))

    return render_template("contact.html")


# @app.route("/agents")
# def agents():
#     agents = [
#         {
#             "name": "Sabrina Young",
#             "title": "Senior Realtor",
#             "area": "Kawasoti",
#             "image": "Sabrina Young.jpg"
#         },
#         {
#             "name": "Sahara Kim",
#             "title": "Senior Realtor",
#             "area": "Bharatpur",
#             "image": "Sahara Kim.jpg"
#         },
#         {
#             "name": "Samuel Mark",
#             "title": "Senior Realtor",
#             "area": "Kathmandu",
#             "image": "Samuel Mark.jpg"
#         }
#     ]
#     return render_template("agents.html", agents=agents)


@app.route("/agents")
def agents():
    return render_template("agents.html")

@app.route("/property")
def property():
    return render_template("property.html")

@app.route("/send_email", methods=["POST"])
def send_email():
    name = request.form.get("name")
    email = request.form.get("email")
    message = request.form.get("message")

    print(f"Email from {name} ({email}): {message}")

    return redirect(url_for("agents"))







if __name__ == "__main__":
    with app.app_context():
        db.create_all()   
    app.run(debug=True)
