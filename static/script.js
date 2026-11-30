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