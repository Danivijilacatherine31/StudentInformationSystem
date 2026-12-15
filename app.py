
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Store student details
students = []

# Home page
@app.route('/')
def home():
    return render_template('index.html', students=students)


# Add student details
@app.route('/add', methods=['POST'])
def add_student():

    name = request.form['name']
    rollno = request.form['rollno']
    department = request.form['department']
    email = request.form['email']

    student = {
        'name': name,
        'rollno': rollno,
        'department': department,
        'email': email
    }

    students.append(student)

    return redirect(url_for('home'))


# Delete student details
@app.route('/delete/<int:index>')
def delete_student(index):

    if 0 <= index < len(students):
        students.pop(index)

    return redirect(url_for('home'))


# Run Flask application
if __name__ == '__main__':
    app.run(debug=True)
