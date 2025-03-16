// Exemplo simples de interatividade com JavaScript

// Função para exibir um alerta quando o usuário clica no botão
function exibirAlerta() {
    alert("Você clicou no botão!");
}

// Função para alterar o conteúdo de um parágrafo quando o botão for clicado
function alterarTexto() {
    const paragrafo = document.getElementById("meuParagrafo");
    paragrafo.textContent = "O conteúdo do parágrafo foi alterado!";
}

// Função para mudar a cor de fundo da página
function mudarCorFundo() {
    document.body.style.backgroundColor = "#f0f0f0";
}

document.getElementById('botaoMudarTexto').onclick = function() {
    document.getElementById('paragrafo').innerText = 'Texto alterado!';
};

