from flask import Flask, jsonify, request, render_template  
from flask_cors import CORS
import os
from dotenv import load_dotenv
from openai import OpenAI
import PyPDF2

load_dotenv()

app = Flask(__name__)
CORS(app)

# Configuração da Groq
client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=os.environ.get("GROQ_API_KEY")
)

# --- FUNÇÃO 1: Ler PDF ---
def ler_pdf(arquivo):
    leitor = PyPDF2.PdfReader(arquivo)
    texto = ""
    for pagina in leitor.pages:
        texto += pagina.extract_text() + "\n"
    return texto

# --- ROTA 1: Página Inicial (FALTAVA ISSO AQUI) ---
@app.route('/', methods=['GET'])
def home():
    return render_template('index.html')

# --- ROTA 2: Classificação ---
@app.route('/analysis', methods=['POST'])
def analyze_email():
    if 'file' not in request.files:
        return jsonify({"erro": "Nenhum arquivo enviado"}), 400
    
    arquivo = request.files['file']
    
    try:
        if arquivo.filename.endswith('.pdf'):
            conteudo_email = ler_pdf(arquivo)
        else:
            conteudo_email = arquivo.read().decode('utf-8')

        prompt_sistema = """
        Você é uma assistente executiva eficiente.
        Analise o email recebido e realize duas tarefas:
        1. Classifique em: "Produtivo" ou "Improdutivo".
        2. Escreva uma sugestão de resposta curta e educada para este email.
        
        Se for "Improdutivo" (spam/promoção), a resposta deve ser um pedido polido para sair da lista.
        Se for "Produtivo", a resposta deve confirmar o recebimento e dizer que responderemos em breve de forma.

        Responda APENAS com o formato JSON: 
        {"categoria": "...", "resposta_sugerida": "..."}
        """


        completion = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "system", "content": prompt_sistema},
                {"role": "user", "content": f"Email para analisar:\n{conteudo_email}"}
            ],
            response_format={"type": "json_object"}
        )

        resposta_ia = completion.choices[0].message.content
        return jsonify({"analise": resposta_ia})

    except Exception as e:
        return jsonify({"erro": f"Falha ao processar: {str(e)}"}), 500

if __name__ == '__main__':
    app.run(debug=True)