import os
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# Tenta ligar ao Gemini com a chave nova AQ...
try:
    from google import genai
    client = genai.Client()  # Lê sozinho GEMINI_API_KEY do Render
    HAS_GEMINI = True
except Exception as e:
    print("Gemini não ligou:", e)
    client = None
    HAS_GEMINI = False

# Respostas OFFLINE - funcionam mesmo sem Google
def resposta_offline(p):
    p = p.lower()
    if "duat" in p:
        return "O DUAT é o documento que prova que o terreno é teu. Precisas de: Cópia do BI, planta do terreno e requerimento."
    if "preço" in p or "preco" in p or "custa" in p or "valor" in p:
        return "Os preços variam por terreno. Me diz qual queres: residencial, comercial ou agrícola?"
    if "horario" in p or "horário" in p or "aberto" in p:
        return "Estamos abertos Seg-Sex: 07h30 - 15h30."
    if "ola" in p or "olá" in p or "bom dia" in p or "boa tarde" in p or p.strip() == "aol":
        return "Olá! Bem-vindo à SG Enterprise. Como posso ajudar? Pergunta sobre DUAT, preços ou terrenos."
    if "onde" in p or "localiza" in p:
        return "Estamos em Maputo, Moçambique. Queres a localização?"
    return None

@app.route("/")
def home():
    # Tenta abrir o index.html que já tens
    try:
        with open("index.html", "r", encoding="utf-8") as f:
            return f.read()
    except:
        return "SG Bot está online! Usa /perguntar"

@app.route("/perguntar", methods=["POST"])
def perguntar():
    data = request.get_json(force=True, silent=True) or {}
    pergunta = data.get("pergunta", "").strip()
    if not pergunta:
        return jsonify({"resposta": "Escreve a tua pergunta."})

    # 1. Tenta OFFLINE primeiro
    off = resposta_offline(pergunta)
    if off:
        return jsonify({"resposta": off})

    # 2. Tenta GEMINI
    if HAS_GEMINI and client:
        try:
            resp = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=f"Tu és SG Bot da SG Enterprise, Moçambique. Responde curto e útil: {pergunta}"
            )
            return jsonify({"resposta": resp.text})
        except Exception as e:
            print("Erro Gemini:", e)

    return jsonify({"resposta": "Olá! Estou com dificuldade de ligar ao Google agora, mas posso ajudar com DUAT, preços e horários. O que precisas? Contacta +27688952830"})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
