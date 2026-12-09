import os
from flask import Flask, request, jsonify
from flask_cors import CORS
app = Flask(__name__)
CORS(app)

try:
    from google import genai
    client = genai.Client()
    HAS_GEMINI = True
except:
    client = None
    HAS_GEMINI = False

def resposta_offline(p):
    p = p.lower().strip()
    if p in ["ola","olá","oi","hi","bom dia","boa tarde","boa noite"]:
        return "Olá! Sou SG Bot 👋 Respondo sobre: Escola, Banco, Governo, Hospital, Mercado, Universidade, Rádio, Hotel, Loja, Indústria, Agricultura, Meteorologia, Tecnologia, Gimo Security Pro, Dados e Router. O que precisas?"
    if "escola" in p or "aula" in p or "matricula" in p: return "ESCOLA: Matrícula: BI, 2 fotos, Certificado anterior. Exames nacionais 10ª e 12ª classe."
    if "universidade" in p or "faculdade" in p or "curso" in p: return "UNIVERSIDADE: Cursos: Direito, Gestão, Informática, Engenharia, Saúde. Precisas de 12ª classe + Exame de admissão."
    if "banco" in p or "m-pesa" in p or "e-mola" in p or "conta" in p: return "BANCO: BCI, BIM, Standard Bank, Moza. Abrir conta: BI + NUIT + Residência. M-Pesa: *150#"
    if "governo" in p or "duat" in p or "nuit" in p or "passaporte" in p or "bi" in p: return "GOVERNO: BI-Conservatória, NUIT-Autoridade Tributária, Passaporte-Migração, DUAT-Cadastro."
    if "hospital" in p or "febre" in p or "doente" in p or "dor" in p: return "HOSPITAL: Emergência liga 117. Hospital Central Maputo 24h. Leva BI e Cartão de saúde."
    if "mercado" in p or "preço" in p or "comprar" in p: return "MERCADO: Arroz 10kg ~900MT, Tomate 1kg ~80MT. Mercados: Xipamanine, Fajardo, Central."
    if "radio" in p or "rádio" in p or "tv" in p: return "RÁDIO: RM 98.7, Cidade 97.9. TV: TVM, STV, Sucesso, Miramar."
    if "hotel" in p or "praia" in p or "viagem" in p: return "HOTEL: Maputo: Polana, Radisson. A partir de 3.500MT/noite."
    if "loja" in p or "roupa" in p or "telefone" in p: return "LOJA: Baixa, Shoprite, Game, Maputo Shopping."
    if "industria" in p or "indústria" in p or "fabrica" in p: return "INDÚSTRIA: Alimentar, Cimento, Mozal, Gás Rovuma. Para abrir fábrica: Alvará Industrial + DUAT + Licença Ambiental."
    if "agricultura" in p or "machamba" in p or "milho" in p: return "AGRICULTURA: Plantio Out-Dez. Milho, Arroz, Tomate, Mandioca. Usa semente certificada + adubo."
    if "tempo" in p or "chuva" in p or "meteorologia" in p or "metrologia" in p or "ciclone" in p: return "METEOROLOGIA: Verão chuvoso Out-Mar, Inverno seco Mai-Ago. Ciclones Dez-Mar."
    if "tecnologia" in p or "internet" in p or "app" in p: return "TECNOLOGIA: Vodacom, Movitel, Tmcel. Para internet rápida usa 4G e limpa cache."
    if "gimo" in p or "hacker" in p or "segurança" in p or "seguranca" in p or "virus" in p: return "GIMO SECURITY PRO 🔒: Proteção contra HACKERS, vírus e roubo de dados. Antivírus, Firewall, Recuperação de conta. WhatsApp: +27688952830"
    if "dados" in p or "senha" in p or "privacidade" in p: return "PROTEÇÃO DE DADOS: Nunca partilhes senha ou PIN M-Pesa. Ativa 2 passos no WhatsApp/Facebook."
    if "router" in p or "wifi" in p or "rede" in p or "lento" in p: return "ROUTER: Desliga 30 seg e liga de novo. Põe no alto, centro da casa. Muda senha se está lento."
    if "terreno" in p: return "SG ENTERPRISE: Terrenos Residencial, Comercial, Agrícola em Maputo/Matola. DUAT + Topografia. WhatsApp: +27688952830"
    if "obrigado" in p: return "De nada! SG Bot sempre aqui 😊"
    return None

HTML = """<!DOCTYPE html><html lang='pt'><head><meta charset='UTF-8'><meta name='viewport' content='width=device-width, initial-scale=1.0'><title>SG BOT</title><style>body{background:#0f172a;color:white;font-family:Arial;padding:15px;margin:0}h1{color:#22c55e;margin:0}.badge{background:#22c55e;color:#000;padding:6px 12px;border-radius:20px;font-size:13px;font-weight:bold;display:inline-block;margin-top:5px}.btns{display:flex;flex-wrap:wrap;gap:8px;margin:15px 0}.btns button{padding:10px 14px;border-radius:20px;border:1px solid #334155;background:#1e293b;color:white;cursor:pointer}#chat{background:#1e293b;border-radius:15px;padding:15px;min-height:250px;margin-bottom:80px}.msg{background:#334155;padding:12px;border-radius:12px;margin-bottom:10px;line-height:1.5}#box{position:fixed;bottom:10px;left:10px;right:10px;display:flex;gap:8px;background:#0f172a;padding:5px}#pergunta{flex:1;padding:14px;border-radius:25px;border:none;outline:none}#enviar{background:#ef4444;color:white;border:none;padding:0 20px;border-radius:25px;font-size:18px;cursor:pointer}</style></head><body><h1>SG BOT<br>PROFISSIONAL 🇲🇿</h1><span class='badge'>● ONLINE • MOÇAMBIQUE • OFFLINE + GEMINI</span><div class='btns'><button onclick="rapido('Ola')">Atendimento</button><button onclick="rapido('Como abrir conta no banco?')">Banco</button><button onclick="rapido('Fui hackeado, ajuda Gimo Security Pro')">Gimo Security Pro</button><button onclick="rapido('Router está lento')">Router</button><button onclick="rapido('Previsão do tempo em Maputo')">Meteorologia</button><button onclick="rapido('Como tratar DUAT?')">DUAT</button><button onclick="rapido('Hospital mais próximo')">Hospital</button><button onclick="rapido('Preço do arroz')">Mercado</button></div><div id='chat'><div class='msg'>Olá! Sou SG Bot Profissional da SG Enterprise. 👋 Respondo sobre Escola, Banco, Governo, Hospital, Mercado, Universidade, Rádio, Hotel, Loja, Indústria, Agricultura, Meteorologia, Tecnologia, Gimo Security Pro, Dados e Router.<br><br>Nunca vou pedir tua senha ou PIN M-Pesa.<br>WhatsApp: +27688952830<br>Desenvolvido por SG Enterprise - Sergio Joao Cumbane</div></div><div id='box'><input id='pergunta' placeholder='Escreve aqui...'><button id='enviar' onclick='enviar()'>➤</button></div><script>async function enviar(){let i=document.getElementById('pergunta');let t=i.value.trim();if(!t)return;add('Tu: '+t);i.value='';add('SG Bot a escrever...');try{let r=await fetch('/perguntar',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({pergunta:t})});let d=await r.json();document.getElementById('chat').lastChild.remove();add('SG Bot: '+d.resposta);}catch(e){document.getElementById('chat').lastChild.remove();add('SG Bot: Offline, tenta de novo. WhatsApp: +27688952830');}}function add(t){let d=document.createElement('div');d.className='msg';d.innerText=t;document.getElementById('chat').appendChild(d);window.scrollTo(0,document.body.scrollHeight);}function rapido(t){document.getElementById('pergunta').value=t;enviar();}document.getElementById('pergunta').addEventListener('keypress',e=>{if(e.key==='Enter')enviar();});</script></body></html>"""

@app.route("/")
def home():
    return HTML

@app.route("/perguntar", methods=["POST"])
def perguntar():
    data = request.get_json(force=True, silent=True) or {}
    pergunta = data.get("pergunta","").strip()
    if not pergunta: return jsonify({"resposta":"Escreve a tua pergunta."})
    off = resposta_offline(pergunta)
    if off: return jsonify({"resposta": off})
    if HAS_GEMINI and client:
        try:
            resp = client.models.generate_content(model="gemini-2.5-flash", contents=f"Tu és SG Bot Moçambique. Responde curto em português de Moçambique: {pergunta}")
            return jsonify({"resposta": resp.text})
        except: pass
    return jsonify({"resposta":"Posso ajudar com Escola, Banco, Governo, Hospital, Mercado, Universidade, Rádio, Hotel, Loja, Indústria, Agricultura, Meteorologia, Tecnologia, Gimo Security Pro, Dados e Router. O que precisas?"})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
