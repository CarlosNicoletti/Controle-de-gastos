const campoValor = document.getElementById("valor");

campoValor.addEventListener("input", () => {
  const numeros = campoValor.value.replace(/\D/g, "");
  if (numeros === "") {
    campoValor.value = "";
    return;
  }
  const valor = Number(numeros) / 100;
  campoValor.value = valor.toLocaleString("pt-BR", { minimumFractionDigits: 2 });
});

// Mostra o campo de nova categoria quando "+ Nova categoria" é escolhido
const campoCategoria = document.getElementById("categoria");
const campoNovaCategoria = document.getElementById("nova-categoria");

// Troca a lista pelo campo de texto, no mesmo lugar
function mostrarCampoNovo() {
  campoCategoria.hidden = true;
  campoNovaCategoria.hidden = false;
  campoNovaCategoria.required = true;
  campoNovaCategoria.focus();
}

// Volta para a lista, se o campo de texto ficar vazio
function voltarParaLista() {
  campoNovaCategoria.hidden = true;
  campoNovaCategoria.required = false;
  campoCategoria.hidden = false;
  campoCategoria.value = "";
}

campoCategoria.addEventListener("change", () => {
  if (campoCategoria.value === "__nova__") {
    mostrarCampoNovo();
  }
});

campoNovaCategoria.addEventListener("blur", () => {
  if (campoNovaCategoria.value.trim() === "") {
    voltarParaLista();
  }
});

// Pede confirmação antes de excluir
document.querySelectorAll(".form-excluir").forEach((form) => {
  form.addEventListener("submit", (evento) => {
    const descricao = form.dataset.descricao;
    if (!confirm(`Excluir "${descricao}"?`)) {
      evento.preventDefault();
    }
  });
});