// Simulação de orçamento (Trabalho 1) adaptada para o Flask (Trabalho 2).
// O cálculo aqui é apenas uma prévia para o usuário: o valor oficial
// é recalculado no servidor com os preços salvos no banco de dados.

const form = document.getElementById("form-orcamento");
const chips = document.querySelectorAll(".chip-input");
const btncalc = document.getElementById("btn-calcular");
const resultado = document.getElementById("resultado");
const btnreset = document.getElementById("btn-reset");

function formatarBRL(valor) {
  return valor.toLocaleString("pt-BR", { style: "currency", currency: "BRL" });
}

function calcularTotal() {
  let valorTotal = 0;

  chips.forEach(function (chip) {
    if (chip.checked) {
      const preco = Number(chip.dataset.preco);
      const campoQtd = document.getElementById("qtd-" + chip.id);
      const qtd = campoQtd ? Math.max(1, Number(campoQtd.value) || 1) : 1;
      valorTotal += preco * qtd;
    }
  });

  resultado.innerText = "Total: " + formatarBRL(valorTotal);
  return valorTotal;
}

btncalc.addEventListener("click", calcularTotal);

// Atualiza o total automaticamente ao marcar itens ou mudar quantidades
form.addEventListener("change", function (event) {
  if (event.target.matches(".chip-input, .chip-qtd")) calcularTotal();
});
form.addEventListener("input", function (event) {
  if (event.target.matches(".chip-qtd")) calcularTotal();
});

btnreset.addEventListener("click", function (event) {
  // Evita o reset nativo (que restauraria valores/itens vindos de um POST com erro)
  // e limpa de fato todos os campos preenchíveis, preservando o csrf_token.
  event.preventDefault();
  form.querySelectorAll("input:not([type='hidden']):not([type='submit']):not([type='checkbox']), select, textarea").forEach(function (campo) {
    if (campo.classList.contains("chip-qtd")) {
      campo.value = "1";
    } else {
      campo.value = "";
    }
    campo.classList.remove("is-invalid");
  });
  chips.forEach(function (chip) {
    chip.checked = false;
  });
  form.querySelectorAll(".invalid-feedback, .alert-danger, .alert-warning").forEach(function (el) {
    el.remove();
  });
  calcularTotal();
});

// Validação rápida no navegador antes de enviar (o servidor valida de novo)
form.addEventListener("submit", function (event) {
  const algumItem = Array.from(chips).some(function (chip) {
    return chip.checked;
  });
  if (!algumItem) {
    event.preventDefault();
    alert("Selecione pelo menos um item para o orçamento.");
  }
});

// Ao voltar com erro do servidor, os itens já vêm marcados: mostra o total
calcularTotal();
