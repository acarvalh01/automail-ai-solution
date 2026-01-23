# 📧 AutoMail AI - Classificador Inteligente de Emails

> Uma aplicação Full Stack que utiliza Inteligência Artificial para triagem automática de emails e geração de respostas sugeridas.

## 📌 Sobre o Projeto
O **AutoMail AI** analisa emails (via upload de arquivos ou texto direto), classifica em "Produtivo" ou "Improdutivo" e gera respostas automáticas usando LLMs.

## 🚀 Funcionalidades
* **Triagem Inteligente:** Classificação automática baseada em contexto (Trabalho vs. Spam/Promoções).
* **Múltiplas Entradas:** Upload de PDF/TXT ou Texto direto.
* **Sugestão de Resposta:** A IA redige um rascunho de resposta educada e coerente com a categoria do email.
* **Interface Moderna:** Feedback visual de carregamento, sistema de abas para alternância de modos e design responsivo.
* **Consistência:** Parâmetros de temperatura ajustados para garantir respostas determinísticas e profissionais.

## 🛠️ Tecnologias
* **Backend:** Python (Flask), PyPDF2.
* **Frontend:** HTML5, CSS3, JavaScript.
* **Inteligência Artificial:** Integração com Groq Cloud (Llama 3).
* **Manipulação de Arquivos:** PyPDF2.
* **Ambiente:** Variáveis de ambiente (.env) para segurança de chaves de API.
  
## ⚡ Como Rodar o Projeto
* **Pré-requisitos:** Python 3.8+ instalado, Uma chave de API da Groq Cloud.
  
1. Clone o repositório.
2. Ambiente Vitual:
  # Windows
  `python -m venv venv`
  `.\venv\Scripts\Activate`

  # Linux/Mac
  `python3 -m venv venv`
  `source venv/bin/activate`
  
3. Instale dependências: `pip install flask flask-cors openai python-dotenv pypdf2`.
4. Crie um arquivo `.env` com sua `GROQ_API_KEY`.
5. Rode: `python app.py`.
6. Acesse: `http://127.0.0.1:5000`.

---
Desenvolvido por Ana Laysa Carvalho.
* **linkedin.com/in/ana-laysa-carvalho-83ab49207**
