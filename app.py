from flask import Flask, request
import json
import os
app = Flask(__name__)

PASSWORD_FILE = "passwords.txt"


if os.path.exists(PASSWORD_FILE):
    with open(PASSWORD_FILE, "r") as f:
        passwords = json.load(f)
else:
    passwords = {}



@app.route('/')
def home():
    return '''
        <h1>Hello, Password Manager!</h1>
        <p>Choose an action below:</p>
        <ul>
            <li><a href="/add">Add a New Password</a></li>
            <li><a href="/view">View Saved Passwords</a></li>
        </ul>
    '''


@app.route('/add', methods=['GET', 'POST'])
def add_password():
    if request.method == 'POST':
        website = request.form['website']
        username = request.form['username']
        password = request.form['password']

        
        passwords[website] = {"username": username, "password": password}

        
        with open(PASSWORD_FILE, "w") as f:
            json.dump(passwords, f)

        return f"Password for {website} added successfully!<br><a href='/'>Go back home</a>"

    
    return '''
        <h2>Add a New Password</h2>
        <form method="POST">
            Website: <input type="text" name="website" required><br>
            Username: <input type="text" name="username" required><br>
            Password: <input type="password" name="password" required><br>
            <input type="submit" value="Add Password">
        </form>
        <br><a href='/'>Go back home</a>
    '''


@app.route('/view')
def view_passwords():
    if not passwords:
        return "<h2>No passwords saved yet!</h2><br><a href='/'>Go back home</a>"

    result = "<h2>Saved Passwords:</h2><ul>"
    for site, creds in passwords.items():
        result += f"<li><b>{site}</b>: {creds['username']} / {creds['password']} - <a href='/delete/{site}'>Delete</a></li>"
    result += "</ul><br><a href='/'>Go back home</a>"
    return result


@app.route('/delete/<website>')
def delete_password(website):
    if website in passwords:
        del passwords[website]
        
        with open(PASSWORD_FILE, "w") as f:
            json.dump(passwords, f)
        return f"Password for {website} deleted.<br><a href='/view'>Go back</a>"
    else:
        return f"No password found for {website}.<br><a href='/view'>Go back</a>"

if __name__ == '__main__':
    app.run(debug=True)