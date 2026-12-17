from flask import Flask, render_template, redirect, request
app=Flask(__name__)

students=[{'name':'Jam', 'regno':101, 'cgpa': 10},
          {'name':'lam', 'regno':102, 'cgpa': 9},
          {'name':'Jay', 'regno':103, 'cgpa': 6},
          {'name':'Jim', 'regno':104, 'cgpa': 8}]

@app.route('/')
def home():
    return render_template('index.html', students=students)

@app.route('/addStudent', methods=['POST'])
def save():
    student ={
        "name":request.form['name'],
        "regno":request.form['regno'],
        "cgpa":request.form['cgpa']
    }
    students.append(student);
    return redirect('/')

@app.route('/delete/<student_name>')
def delete(student_name):
    global students
    students = [s for s in students if s['name']!= student_name]
    return redirect('/')

if __name__=='__main__':
    app.run(debug=True)