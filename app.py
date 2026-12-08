# SG BOT PROFISSIONAL - VERSÃO MOÇAMBIQUE
from flask import Flask, render_template_string, request, jsonify
import datetime
import json
from google import genai
client = genai.Client(api_key="AQ.Ab8RN6IOPB7ylOv-T8hID7jNmw0WTJqy_Y9ko20hXyJOmwIL4A")

app = Flask(__name__)

# DADOS DO DESENVOLVEDOR - SG ENTERPRISE
DEV = {
    "nome": "Sergio Joao Cumbane",
    "email": "sergiojoao108@gmail.com",
    "telefone": "0688952830",
    "empresa": "SG ENTERPRISE"
}

# DADOS QUE TU MUDAS PARA CADA CLIENTE EM MOÇAMBIQUE
EMPRESA = {
    "nome": "SG ENTERPRISE",
    "cliente": "Exemplo: Município de Maputo",
    "tipo": "Governo / Banco / Indústria - Moçambique",
    "contacto": "+27688952830",
    "horario": "Seg - Sex: 07h30 - 15h30",
    "moeda": "MT - Metical",
    "cidade": "Maputo, Moçambique"
}

HTML = """
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>SG BOT PROFISSIONAL - Moçambique</title>
<style>
* {margin:0; padding:0; box-sizing:border-box; font-family: Arial, sans-serif;}
body {background:#0f172a; color:white; display:flex; flex-direction:column; height:100vh;}
.header {background:#1e293b; padding:15px 20px; display:flex; justify-content:space-between; align-items:center; border-bottom:2px solid #dc2626;}
.logo {font-size:20px; font-weight:bold;} .logo span{color:#22c55e;}
.badge {background:#22c55e; color:black; padding:5px 10px; border-radius:20px; font-size:12px; font-weight:bold;}
.topbar {background:#1e293b; padding:10px 20px; display:flex; gap:10px; flex-wrap:wrap;}
.topbar button {background:#334155; color:white; border:1px solid #475569; padding:8px 14px; border-radius:20px; cursor:pointer;}
.topbar button.active {background:#dc2626; color:white; border-color:#dc2626; font-weight:bold;}
.chat {flex:1; overflow-y:auto; padding:20px; display:flex; flex-direction:column; gap:12px;}
.msg {max-width:80%; padding:12px 15px; border-radius:15px; line-height:1.5; font-size:15px;}
.bot {background:#1e293b; align-self:flex-start; border-bottom-left-radius:2px;}
.user {background:#22c55e; color:black; align-self:flex-end; border-bottom-right-radius:2px; font-weight:500;}
.input-area {padding:15px; background:#1e293b; display:flex; gap:10px;}
input {flex:1; padding:14px; border-radius:25px; border:none; outline:none; font-size:15px;}
.send {background:#dc2626; color:white; border:none; padding:0 22px; border-radius:25px; font-weight:bold; cursor:pointer; font-size:16px;}
.footer {text-align:center; font-size:11px; color:#94a3b8; padding:6px;}
</style>
</head>
<body>
<div class="header">
  <div class="logo">SG BOT <span>PROFISSIONAL</span> 🇲🇿</div>
  <div class="badge">● ONLINE • MOÇAMBIQUE • AUDITORIA ATIVA</div>
</div>
<div class="topbar" id="deps">
  <button onclick="setDep(this,'Atendimento')" class="active">Atendimento</button>
  <button onclick="setDep(this,'Financeiro')">Financeiro</button>
  <button onclick="setDep(this,'Recursos Humanos')">Recursos Humanos</button>
  <button onclick="setDep(this,'Suporte Técnico')">Suporte Técnico</button>
  <button onclick="setDep(this,'Reclamações')">Reclamações</button>
</div>
<div class="chat" id="chat">
  <div class="msg bot">Olá! Sou o <b>SG Bot Profissional</b> da <b>{{cliente}}</b> em {{cidade}}.<br>Escolhe um departamento em cima e faz a tua pergunta. Nunca vou pedir a tua senha, PIN ou código M-Pesa / e-Mola.<br>Horário: {{horario}} | Contacto: {{contacto}}<br>Desenvolvido por SG Enterprise - Sergio Joao Cumbane</div>
</div>
<div class="input-area">
  <input id="pergunta" placeholder="Escreve aqui a tua pergunta..." onkeypress="if(event.key==='Enter') enviar()">
  <button class="send" onclick="enviar()">➤</button>
</div>
<div class="footer">SG Enterprise • Conforme Lei nº 22/2011 - Protecção de Dados Pessoais • {{tipo}} • Contacto Dev: 0688952830</div>
<script>
let dep = "Atendimento";
function setDep(btn, d){ dep=d; document.querySelectorAll('#deps button').forEach(b=>b.classList.remove('active')); btn.classList.add('active'); }
async function enviar(){
  let inp=document.getElementById('pergunta');
  let texto=inp.value.trim(); if(!texto) return;
  let chat=document.getElementById('chat');
  chat.innerHTML += `<div class="msg user">${texto}</div>`;
  inp.value=''; chat.scrollTop=chat.scrollHeight;
  chat.innerHTML += `<div class="msg bot" id="loading">A escrever...</div>`;
  let res = await fetch('/perguntar', {method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify({pergunta:texto, departamento:dep})});
  let data = await res.json();
  document.getElementById('loading').remove();
  chat.innerHTML += `<div class="msg bot"><b>[${dep}]</b> ${data.resposta}</div>`;
  chat.scrollTop=chat.scrollHeight;
}
</script>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML, cliente=EMPRESA["cliente"], horario=EMPRESA["horario"], contacto=EMPRESA["contacto"], tipo=EMPRESA["tipo"], cidade=EMPRESA["cidade"])

@app.route("/perguntar", methods=["POST"])
def perguntar():
    dados = request.json
    pergunta = dados.get("pergunta", "")
    dep = dados.get("departamento", "Atendimento")

    prompt = f"""
    Tu és SG Bot Profissional da {EMPRESA['cliente']} em {EMPRESA['cidade']}, Moçambique.
    Departamento: {dep}
    REGRAS OBRIGATÓRIAS PARA MOÇAMBIQUE:
    1. NUNCA peças senha, PIN, CVV, OTP, código M-Pesa, e-Mola ou mKesh.
    2. NUNCA inventes leis, taxas ou documentos. Usa só leis de Moçambique.
    3. Moeda é Metical (MT). Não uses Rand (R).
    4. Se não souberes, diz: "Vou transferir para agente humano: {EMPRESA['contacto']}"
    5. Responde em português de Moçambique, formal, curto e profissional.
    6. Cumpre Lei nº 22/2011 - Protecção de Dados Pessoais de Moçambique.
    7. Horário: {EMPRESA['horario']}
    8. Documentos comuns em Moçambique: Bilhete de Identidade, NUIT, Passaporte, Comprovativo de residência.
    Pergunta: {pergunta}
    """
    try:
        resp = client.models.generate_content(model="gemini-2.0-flash", contents=prompt)
        texto = resp.text.replace("\n", "<br>")
        with open("sg_audit_log_moz.jsonl", "a", encoding="utf-8") as f:
            f.write(json.dumps({"data": str(datetime.datetime.now()), "dep": dep, "pergunta": pergunta, "resposta": texto[:500]}, ensure_ascii=False) + "\n")
        return jsonify({"resposta": texto})
    except Exception as e:
        return jsonify({"resposta": f"Sistema temporariamente indisponível. Contacta {EMPRESA['contacto']}"})

if __name__ == "__main__":
    print("SG BOT MOÇAMBIQUE a correr em http://127.0.0.1:5000")
    app.run(host="0.0.0.0", port=5000, debug=True)