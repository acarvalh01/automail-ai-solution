from flask import Flask, jsonify, request, render_template  
from flask_cors import CORS
import os
from dotenv import load_dotenv
from openai import OpenAI
import PyPDF2

load_dotenv()

app = Flask(__name__)
CORS(app)

# ---Configuração da Groq---
client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=os.environ.get("GROQ_API_KEY")
)

# ---FUNÇÃO 1: Ler PDF ---
def ler_pdf(arquivo):
    leitor = PyPDF2.PdfReader(arquivo)
    texto = ""
    for i, pagina in enumerate(leitor.pages):
        if i >= 3: 
            break
        texto += pagina.extract_text() + "\n"
    return texto

# --- ROTA 1: Página Inicial ---
@app.route('/', methods=['GET'])
def home():
    return render_template('index.html')

# --- ROTA 2: Aceita Arquivo OU Texto ---
@app.route('/analysis', methods=['POST'])
def analyze_email():
    conteudo_email = ""
    
    try:
        # --- 1. Verifica se veio um ARQUIVO ---
        if 'file' in request.files and request.files['file'].filename != '':
            arquivo = request.files['file']
            filename = arquivo.filename.lower()

            # VALIDAÇÃO DE TIPO DE ARQUIVO
            if filename.endswith('.pdf'):
                conteudo_email = ler_pdf(arquivo)
            elif filename.endswith('.txt'):
                conteudo_email = arquivo.read().decode('utf-8')
            else:
                return jsonify({"erro": "Formato inválido! Envie apenas arquivos .PDF ou .TXT"}), 400
        
        # --- 2. Verifica se veio TEXTO direto ---
        elif 'text' in request.form and request.form['text'].strip() != '':
            conteudo_email = request.form['text']
            
        else:
            return jsonify({"erro": "Envie um arquivo ou cole o texto"}), 400

        # ---Prompt - IA---
        prompt_sistema = """
        Você é uma IA assistente executiva especializada em triagem de emails.
        Sua missão é filtrar mensagens com precisão e consistência.

        CRITÉRIOS DE CLASSIFICAÇÃO:
        - "Produtivo": Emails relacionados a trabalho, projetos, dúvidas de clientes, RH, financeiro, agendamentos ou solicitações diretas.
        - "Improdutivo": Spam, propagandas, newsletters, promoções de vendas não solicitadas, correntes ou phishing.

        TAREFAS:
        1. Classifique a categoria estritamente baseada nos critérios acima.
        2. Escreva uma sugestão de resposta curta e profissional.
        3. Inicie o texto com Prezado(a) [Nome] de quem enviou e finalise com "Atenciosamente, [Seu nome]!".

        RESPOSTA JSON OBRIGATÓRIA: 
        {"categoria": "...", "resposta_sugerida": "..."}
        """

        completion = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "system", "content": prompt_sistema},
                {"role": "user", "content": f"Email para analisar:\n{conteudo_email}"}
            ],
            response_format={"type": "json_object"},
        )

        resposta_ia = completion.choices[0].message.content
        return jsonify({"analise": resposta_ia})

    except Exception as e:
        return jsonify({"erro": f"Falha ao processar: {str(e)}"}), 500

if __name__ == '__main__':
    app.run(debug=True)