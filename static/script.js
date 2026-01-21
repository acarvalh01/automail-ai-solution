const fileInput = document.getElementById('fileInput');
const fileNameSpan = document.getElementById('fileName');

// Mostra o nome do arquivo quando selecionado
fileInput.addEventListener('change', function() {
    if (this.files && this.files.length > 0) {
        fileNameSpan.textContent = this.files[0].name;
    }
});

async function enviarArquivo() {
    const file = fileInput.files[0];
    if (!file) {
        alert("Por favor, selecione um arquivo primeiro!");
        return;
    }

    // Interface: Mostra carregando
    const btn = document.getElementById('btnEnviar');
    const spinner = document.getElementById('loading');
    const resDiv = document.getElementById('resultado');
    
    btn.disabled = true;
    btn.innerText = "Analisando...";
    spinner.style.display = "block";
    resDiv.style.display = "none";

    const formData = new FormData();
    formData.append('file', file);

    try {
        const response = await fetch('http://127.0.0.1:5000/analysis', {
            method: 'POST',
            body: formData
        });

        const data = await response.json();
        
        // Exibe o resultado
        resDiv.className = response.ok ? 'sucesso' : 'erro';
        resDiv.style.display = "block";
        
        if (data.analise) {
            // Formata o JSON bonito se vier como texto
            try {
                const jsonAnalise = JSON.parse(data.analise);
                resDiv.innerHTML = `<strong>Categoria:</strong> ${jsonAnalise.categoria}<br><br><strong>Sugestão de Resposta:</strong> ${jsonAnalise.resposta_sugerida}`;
            } catch(e) {
                resDiv.innerText = data.analise;
            }
        } else {
            resDiv.innerText = data.erro || "Erro desconhecido";
        }

    } catch (error) {
        resDiv.className = 'erro';
        resDiv.style.display = "block";
        resDiv.innerText = "Erro na conexão: " + error.message;
    } finally {
        // Restaura os botões
        btn.disabled = false;
        btn.innerText = "Analisar com IA";
        spinner.style.display = "none";
    }
}