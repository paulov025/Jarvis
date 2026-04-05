from flask import Flask, send_from_directory
import os

app = Flask(__name__)

# PAGINA
@app.route('/')
def home():
    return send_from_directory('web', 'index.html')

@app.route('/style.css')
def css():
    return send_from_directory('web', 'style.css')

# ===== LUZ =====
@app.route('/ligar')
def ligar():
    arduino.write(b'1')
    return "Ligado"

@app.route('/desligar')
def desligar():
    arduino.write(b'0')
    return "Desligado"


# ===== ABRIR =====
@app.route('/abrir_chrome')
def abrir_chrome():
    os.startfile("C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe")
    return "Chrome aberto"

@app.route('/abrir_opera')
def abrir_opera():
    os.startfile(r"C:\Users\Paulo\AppData\Local\Programs\Opera GX\opera.exe")
    return "Opera aberto"

@app.route('/abrir_vscode')
def abrir_vscode():
    os.startfile("C:\\Users\\Paulo\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe")
    return "VS Code aberto"

@app.route('/abrir_calc')
def abrir_calc():
    os.system("calc")
    return "Calculadora aberta"

# ===== FECHAR =====
@app.route('/fechar_chrome')
def fechar_chrome():
    os.system("taskkill /f /im chrome.exe")
    return "Chrome fechado"

@app.route('/fechar_opera')
def fechar_opera():
    os.system("taskkill /f /im opera.exe")
    return "Opera fechado"

@app.route('/fechar_vscode')
def fechar_vscode():
    os.system("taskkill /f /im Code.exe")
    return "VS Code fechado"

@app.route('/fechar_calc')
def fechar_calc():
    os.system("taskkill /f /im Calculator.exe")
    return "Calculadora fechada"

#===== IA======
@app.route('/chat', methods=['POST'])
def chat():
    data = request.json
    mensagem = data.get("mensagem")

    resposta = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "Você é o Jarvis, assistente inteligente."},
            {"role": "user", "content": mensagem}
        ]
    )

    texto = resposta.choices[0].message.content
    return jsonify({"resposta": texto})




# ===== MODO DESCANSO =====
@app.route('/modo_descanso')
def descanso():
    os.system("taskkill /f /im chrome.exe")
    os.system("taskkill /f /im opera.exe")
    os.system("taskkill /f /im Code.exe")
    return "Tudo fechado"

app.run(host='0.0.0.0', port=5000)
