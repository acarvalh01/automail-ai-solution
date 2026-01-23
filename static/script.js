let modoAtual = 'file'; // Começa no modo arquivo

// 1. Alternar entre Abas
function alternarAba(modo) {
    modoAtual = modo;
    
    // Muda a cor dos botões
    document.getElementById('tabFile').className = modo === 'file' ? 'tab active' : 'tab';
    document.getElementById('tabText').className = modo === 'text' ? 'tab active' : 'tab';
    
    // Esconde uma div e mostra a outra
    document.getElementById('sectionFile').style.display = modo === 'file' ? 'block' : 'none';
    document.getElementById('sectionText').style.display = modo === 'text' ? 'block' : 'none';
    
    // Limpa erros/resultados antigos
    document.getElementById('resultado').style.display = 'none';
}

// 2. Atualizar nome do arquivo
const fileInput = document.getElementById('fileInput');
if(fileInput) {
    fileInput.addEventListener('change', function() {
        if(this.files[0]) document.getElementById('fileName').innerText = this.files[0].name;
    });
}

// 3. Resetar Tela
function resetarTela() {
    fileInput.value = "";
    document.getElementById('textInput').value = "";
    document.getElementById('fileName').innerText = "Clique para escolher um arquivo";
    document.getElementById('resultado').style.display = 'none';
}

// 4. Enviar para a IA
async function enviarConteudo() {
    const btn = document.getElementById('btnEnviar');
    const spinner = document.getElementById('loading');
    const resDiv = document.getElementById('resultado');
    const textInput = document.getElementById('textInput');
    
    const formData = new FormData();

    if (modoAtual === 'file') {
        const arquivo = fileInput.files[0];

        // 1. Verifica se selecionou
        if (!arquivo) {
            alert("Por favor, selecione um arquivo!");
            return;
        }

        // 2. NOVA VALIDAÇÃO: Verifica a extensão
        const nomeArquivo = arquivo.name.toLowerCase();
        if (!nomeArquivo.endsWith('.pdf') && !nomeArquivo.endsWith('.txt')) {
            alert("Erro: Apenas arquivos PDF ou TXT são permitidos!");
            // Limpa o input para forçar nova escolha
            fileInput.value = ""; 
            document.getElementById('fileName').innerText = "Clique para escolher um arquivo";
            return;
        }

        formData.append('file', arquivo);

    } else {
        if (!textInput.value.trim()) { alert("Digite o texto!"); return; }
        formData.append('text', textInput.value);
    }

    btn.disabled = true;
    btn.innerText = "Processando...";
    spinner.style.display = "block";
    resDiv.style.display = "none";

    try {
        const response = await fetch('http://127.0.0.1:5000/analysis', {
            method: 'POST',
            body: formData
        });

        const data = await response.json();
        resDiv.style.display = "block";
        resDiv.className = response.ok ? 'sucesso' : 'erro';

        if (data.analise) {
            try {
                const json = JSON.parse(data.analise);
                resDiv.innerHTML = `<strong>Categoria:</strong> ${json.categoria}<br><br><strong>Resposta:</strong><br>${json.resposta_sugerida}`;
            } catch(e) { resDiv.innerText = data.analise; }
        } else {
            resDiv.innerText = data.erro || "Erro";
        }
    } 
    
    catch (e) {
        resDiv.innerText = "Erro: " + e.message;
        resDiv.style.display = "block";
    } 
    
    finally {
        btn.disabled = false;
        btn.innerText = "Analisar com IA";
        spinner.style.display = "none";
    }
}