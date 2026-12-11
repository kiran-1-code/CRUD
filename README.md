# EX.No: 03 DEVELOP A DJANGO-BASED CRUD APPLICATION
## Date: 17-10-2026
## AIM

To develop a Django-based web application that performs CRUD (Create, Read, Update, and Delete) operations on student records.

## ALGORITHM

1. Create a Django project and an application.
2. Define the `Student` model with the required fields (Name and Email).
3. Run migrations to create the database table.
4. Configure URL routing for Home, Add, Update, and Delete operations.
5. Create the `home()` view to retrieve and display all student records.
6. Create the `add()` view to insert a new student record into the database.
7. Create the `update()` view to modify an existing student record using its ID.
8. Create the `delete()` view to remove a student record using its ID.
9. Design the HTML page with separate forms/buttons for Add, View, Update, and Delete operations.
10. Run the Django development server and perform all CRUD operations through the web browser.

## PROGRAM
```
##base.html

<!DOCTYPE html>
<html>
<head>
    <title>Student Management System</title>
</head>
<body>

    <h1>Student Management System</h1>

    <nav>
        <a href="/">Dashboard</a> |
        <a href="/students/">View Students</a> |
        <a href="/students/add/">Add Student</a>
    </nav>

    <hr>

    {% block content %}
    {% endblock %}

</body>
</html>

##dashboard.html

{% extends 'students/base.html' %}

{% block content %}

<h2>Dashboard</h2>

<p>Welcome to the Student Management System!</p>

<div>
    <h3>Manage Students</h3>
    <p>Add, view, update and delete student records.</p>

    <a href="/students/add/">Add New Student</a>
    <br><br>
    <a href="/students/">View All Students</a>
</div>

{% endblock %}

##view_students.html

{% extends 'students/base.html' %}

{% block content %}

<h2>All Students</h2>

<table border="1" cellpadding="10">
    <tr>
        <th>ID</th>
        <th>Name</th>
        <th>Register Number</th>
        <th>Department</th>
        <th>Year</th>
        <th>Phone Number</th>
        <th>Date of Birth</th>
    </tr>

    {% for student in students %}
    <tr>
        <td>{{ student.id }}</td>
        <td>{{ student.name }}</td>
        <td>{{ student.register_number }}</td>
        <td>{{ student.department }}</td>
        <td>{{ student.year }}</td>
        <td>{{ student.phone_number }}</td>
        <td>{{ student.date_of_birth }}</td>
    </tr>
    {% empty %}
    <tr>
        <td colspan="7">No students found.</td>
    </tr>
    {% endfor %}

</table>

{% endblock %}

##add_student.html

{% extends 'students/base.html' %}

{% block content %}

<h2>Add New Student</h2>

<form method="POST">
    {% csrf_token %}

    <label>Student Name:</label><br>
    <input type="text" name="name" required>
    <br><br>

    <label>Register Number:</label><br>
    <input type="text" name="register_number" required>
    <br><br>

    <label>Department:</label><br>
    <input type="text" name="department" required>
    <br><br>

    <label>Year:</label><br>
    <input type="number" name="year" min="1" required>
    <br><br>

    <label>Phone Number:</label><br>
    <input type="text" name="phone_number" required>
    <br><br>

    <label>Date of Birth:</label><br>
    <input type="date" name="date_of_birth" required>
    <br><br>

    <button type="submit">Save Student</button>

</form>

{% endblock %}
```


## OUTPUT
<img width="700" height="500" alt="fwadex3o" src="https://github.com/user-attachments/assets/0848ed21-bcd7-428a-aeeb-620da893803c" />



## RESULT

A Django-based CRUD web application was successfully developed to perform Create, Read, Update, and Delete operations on student records using SQLite as the backend database.


