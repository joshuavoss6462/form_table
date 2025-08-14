import pip
pip.main(['install', 'flask'])
pip.main(['install', 'sqlite3'])

from flask import Flask, request, render_template
import sqlite3

app = Flask(__name__)

# Database setup
def init_db():
    conn = sqlite3.connect('C:\\Users\\voss3\\OneDrive\\Documents\\Python_Projects\\HTMLformtosql\\database.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

# Route for the form
@app.route('/')
def form():
    return render_template('form.html') # Ensure the HTML file is in the templates folder

# Route to handle form submission
@app.route('/submit', methods=['POST'])
def submit():
    name = request.form['name']
    email = request.form['email']

    # Save to database
    conn = sqlite3.connect('C:\\Users\\voss3\\OneDrive\\Documents\\Python_Projects\\HTMLformtosql\\database.db')
    cursor = conn.cursor()
    cursor.execute('INSERT INTO users (name, email) VALUES (?, ?)', (name, email))
    conn.commit()
    conn.close()

    return f"Thank you, {name}! Your details have been saved."


@app.route('/gettable')
def table():
    connection = sqlite3.connect("C:\\Users\\voss3\\OneDrive\\Documents\\Python_Projects\\HTMLformtosql\\database.db")
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM users")
    rows = cursor.fetchall()
    connection.close()

    # Fetch column names
    column_names = [description[0] for description in cursor.description]

    # Start HTML table
    html_table = '<table border="1">\n<thead>\n<tr>\n'

    # Add column headers
    for column in column_names:
        html_table += f'<th>{column}</th>\n'
    html_table += '</tr>\n</thead>\n<tbody>\n'

    # Add rows
    for row in rows:
        html_table += '<tr>\n'
        for cell in row:
            html_table += f'<td>{cell}</td>\n'
        html_table += '</tr>\n'

    html_table += '</tbody>\n</table>'
    return ''+html_table+''


if __name__ == '__main__':
    init_db()
    app.run(debug=True)
