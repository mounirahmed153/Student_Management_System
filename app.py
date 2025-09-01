from flask import Flask, render_template as r, request, jsonify, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///students.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.secret_key = 'your_secret_key_here'  # Optional, but you can remove this if not needed for session management
db = SQLAlchemy(app)

class AdminSignup(db.Model):
    admin_id = db.Column(db.Integer, primary_key=True)
    admin_name = db.Column(db.String(300), nullable=False)
    admin_email = db.Column(db.String(300), nullable=False)
    admin_password = db.Column(db.String(15), nullable=False)

class AdminLogin(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    admin_name = db.Column(db.String(300), nullable=False)
    admin_password = db.Column(db.String(15), nullable=False)


class Student(db.Model):
    student_name = db.Column(db.String(300), nullable = False)
    student_roll_no = db.Column(db.String(1000000000),primary_key = True)
    student_class = db.Column(db.String(15), nullable = False)
    student_section = db.Column(db.String(15), nullable = False)
    student_blood_group = db.Column(db.String(30), nullable = False)
    student_heigth = db.Column(db.String(5), nullable = False)
    student_weight = db.Column(db.String(5), nullable = False)    


with app.app_context():
    db.create_all()

@app.route('/')
def index():
    return r('index.html')

@app.route('/admin-signup', methods=['POST'])
def adminsignup():
    admin_user_name = request.form.get('admin-username')
    admin_user_email = request.form.get('admin-email')
    admin_user_password = request.form.get('admin-password')

    if len(admin_user_password) > 10:
        new_admin = AdminSignup(admin_name=admin_user_name, admin_email=admin_user_email, admin_password=admin_user_password)
        db.session.add(new_admin)
        db.session.commit()
        return jsonify({"status": "success", "message": "Signup successful!"})
    
    return jsonify({"status": "error", "message": "Password must be longer than 10 characters"})


@app.route('/admin-login', methods=['POST'])
def adminlogin():
    
    login_name = request.form.get('admin-username')
    login_pwd = request.form.get('admin-password')

    admin= AdminSignup.query.filter_by(admin_name = login_name).first()
    
    if admin:
           temp = admin.admin_password
           if login_pwd == temp:
              return r('admin_operations.html')
           else:
                return jsonify({"message": "Incorrect password!"})
    else:
        return jsonify({"message":"Admin not Found"})


@app.route('/add-student', methods =['POST'])
def addStudent():
  name = request.form.get('student-name')
  r_number = request.form.get('student-roll')
  classs = request.form.get('student-class')
  section = request.form.get('student-section')
  blood_group = request.form.get('student-blood-group')
  height = request.form.get('student-height')
  weight = request.form.get('student-weight')

  new_student = Student(student_name = name, student_roll_no = r_number,student_class = classs, student_section = section,student_blood_group = blood_group, student_heigth = height, student_weight = weight)
  db.session.add(new_student)
  db.session.commit()
  
  return r('admin_operations.html', message = "Student added successfully!")


@app.route('/delete-student', methods=['POST'])
def delete():
    temp = request.form.get('student-roll-delete')
    std = Student.query.filter_by(student_roll_no = temp).first()
    if std:
        db.session.delete(std)
        db.session.commit()
        return jsonify({"message":"student deleted sucessfully"+ std.student_roll_no})
    else:
        return jsonify({"message":"student Not found"+ std.student_roll_no})


@app.route('/update-weight', methods=['POST'])
def update_student():
  roll_number =   request.form.get('student-roll-update')
  new_weight = request.form.get('student-weight-update')

  student = Student.query.get(roll_number)
  if student:
      student.student_weight = new_weight
      db.session.commit()
      return jsonify({"message":"Weight updated"})
  else:
      return jsonify({"Message":"Student Not found"})
  
@app.route('/view-all-students', methods=['GET'])
def view_all():
    students = Student.query.all()  # Get all students from the database
    return r('view_all_students.html', students=students)  # Render a template with student data




@app.route('/view-student-detail', methods=['GET'])
def get_student_detail():
    id = request.args.get('id')  # Use `request.args` for GET request parameters
    if id:
        student = Student.query.filter_by(student_roll_no=id).first()
        if student:
            return r('student_detail.html', student=student)
        else:
            return r('error.html', message="Student not found"), 404
    else:
        return r('error.html', message="No student ID provided"), 400








      

if __name__ == "__main__":
    app.run(debug=True)


