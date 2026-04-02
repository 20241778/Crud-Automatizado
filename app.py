from flask import Flask, render_template_string, request, redirect, session

app = Flask(__name__)
app.secret_key = 'test123'

users = []

ADMIN = {
    "username": "admin",
    "password": "1234"
}


# CSS GLOBAL

STYLE = """
<style>
body {
    font-family: Arial, sans-serif;
    background: linear-gradient(135deg, #0f172a, #1e3a8a);
    display: flex;
    justify-content: center;
    align-items: center;
    height: 100vh;
}
.container {
    background: white;
    padding: 30px;
    border-radius: 10px;
    box-shadow: 0 4px 10px rgba(0,0,0,0.1);
    width: 350px;
}
h2 {
    text-align: center;
}
input {
    width: 100%;
    padding: 10px;
    margin: 10px 0;
    border: 1px solid #ccc;
    border-radius: 5px;
}
button {
    width: 100%;
    padding: 10px;
    background: #007bff;
    color: white;
    border: none;
    border-radius: 5px;
    cursor: pointer;
}
button:hover {
    background: #0056b3;
}
a {
    text-decoration: none;
    color: #007bff;
}
.table {
    width: 100%;
    margin-top: 20px;
}
.table td {
    padding: 5px;
}
</style>
"""

# ==============================
# LOGIN
# ==============================
@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        if username == ADMIN['username'] and password == ADMIN['password']:
            session['logged_in'] = True
            return redirect('/dashboard')
        else:
            return STYLE + "<div class='container'><h3>Credenciales incorrectas</h3></div>"

    return render_template_string(STYLE + '''
        <div class="container">
            <h2>Login</h2>
            <form method="post">
                <input name="username" placeholder="Usuario">
                <input name="password" type="password" placeholder="Contraseña">
                <button type="submit">Entrar</button>
            </form>
        </div>
    ''')

# ==============================
# DASHBOARD
# ==============================
@app.route('/dashboard')
def dashboard():
    if not session.get('logged_in'):
        return redirect('/')

    html = STYLE + "<div class='container'><h2>Usuarios</h2>"
    html += "<a href='/create'>➕ Crear Usuario</a><br><br>"

    html += "<table class='table'>"
    for i, user in enumerate(users):
        html += f"<tr><td>{user['name']} - {user['email']}</td>"
        html += f"<td><a href='/edit/{i}'>✏️</a></td>"
        html += f"<td><a href='/delete/{i}'>❌</a></td></tr>"
    html += "</table></div>"

    return html

# ==============================
# CREATE
# ==============================
@app.route('/create', methods=['GET', 'POST'])
def create():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']

        users.append({"name": name, "email": email})
        return redirect('/dashboard')

    return render_template_string(STYLE + '''
        <div class="container">
            <h2>Crear Usuario</h2>
            <form method="post">
                <input name="name" placeholder="Nombre">
                <input name="email" placeholder="Email">
                <button type="submit">Guardar</button>
            </form>
        </div>
    ''')

# ==============================
# EDIT
# ==============================
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    if request.method == 'POST':
        users[id]['name'] = request.form['name']
        users[id]['email'] = request.form['email']
        return redirect('/dashboard')

    user = users[id]
    return render_template_string(STYLE + f'''
        <div class="container">
            <h2>Editar Usuario</h2>
            <form method="post">
                <input name="name" value="{user['name']}">
                <input name="email" value="{user['email']}">
                <button type="submit">Actualizar</button>
            </form>
        </div>
    ''')

# ==============================
# DELETE
# ==============================
@app.route('/delete/<int:id>')
def delete(id):
    users.pop(id)
    return redirect('/dashboard')

# ==============================
# RUN
# ==============================
if __name__ == '__main__':
    app.run(debug=True)

