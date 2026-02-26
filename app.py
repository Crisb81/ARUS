from flask import Flask, render_template_string, request
import os

app = Flask(__name__)
MASTER_PSW = "fabioeunpiccionevolante"

@app.route('/', methods=['GET', 'POST'])
def home():
    msg = ""
    if request.method == 'POST':
        if request.form.get('psw') == MASTER_PSW:
            return '''
            <body style="background:#000;color:#0f0;font-family:monospace;text-align:center;">
                <h1>SISTEMA LAMA ATTIVO</h1>
                <hr>
                <button style="padding:20px;width:80%;margin:10px;">SALVA NUOVO DATO</button><br>
                <button style="padding:20px;width:80%;margin:10px;">LEGGI ARCHIVIO</button>
            </body>
            '''
        msg = "ACCESSO NEGATO"
    
    return f'''
    <body style="background:#000;color:#fff;font-family:monospace;text-align:center;padding-top:50px;">
        <h1>PROGETTO LAMA</h1>
        <form method="POST">
            <input type="password" name="psw" placeholder="Password" style="padding:10px;"><br><br>
            <button type="submit" style="padding:10px 30px;">ENTRA</button>
        </form>
        <p style="color:red;">{msg}</p>
    </body>
    '''

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

