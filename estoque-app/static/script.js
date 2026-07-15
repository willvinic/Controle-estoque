const listaProdutos = document.getElementById("lista-produtos");
const emptyState = document.getElementById("empty-state");
const contagem = document.getElementById("contagem-itens");
const template = document.getElementById("ticket-template");
const docNumber = document.getElementById("doc-number");

const formNovo = document.getElementById("form-novo-produto");
const inputNome = document.getElementById("input-nome");
const inputQuantidade = document.getElementById("input-quantidade");
const entryFeedback = document.getElementById("entry-feedback");

async function carregarProdutos() {
  const resp = await fetch("/api/produtos");
  const produtos = await resp.json();
  renderizarProdutos(produtos);
}

function renderizarProdutos(produtos) {
  listaProdutos.innerHTML = "";
  contagem.textContent = `${produtos.length} ${produtos.length === 1 ? "item" : "itens"}`;
  docNumber.textContent = String(produtos.length + 1).padStart(3, "0");
  emptyState.style.display = produtos.length === 0 ? "block" : "none";

  produtos.forEach((produto) => {
    const node = template.content.cloneNode(true);
    const ticket = node.querySelector(".ticket");
    ticket.dataset.nome = produto.nome;
    node.querySelector(".ticket__nome").textContent = produto.nome;
    node.querySelector(".ticket__qtd").textContent = produto.quantidade;
    listaProdutos.appendChild(node);
  });
}

function mostrarFeedback(el, mensagem, ok) {
  el.textContent = mensagem;
  el.dataset.state = ok ? "ok" : "erro";
  window.clearTimeout(el._timeout);
  el._timeout = window.setTimeout(() => {
    el.textContent = "";
    el.removeAttribute("data-state");
  }, 3500);
}

formNovo.addEventListener("submit", async (evento) => {
  evento.preventDefault();
  const nome = inputNome.value.trim();
  const quantidade = inputQuantidade.value;

  const resp = await fetch("/api/produtos", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ nome, quantidade }),
  });
  const dados = await resp.json();

  if (!resp.ok) {
    mostrarFeedback(entryFeedback, dados.erro || "Não foi possível registrar o item.", false);
    return;
  }

  formNovo.reset();
  mostrarFeedback(entryFeedback, `"${dados.nome}" registrado com sucesso.`, true);
  await carregarProdutos();
});

listaProdutos.addEventListener("click", async (evento) => {
  const ticket = evento.target.closest(".ticket");
  if (!ticket) return;
  const nome = ticket.dataset.nome;

  if (evento.target.classList.contains("ticket__remover")) {
    if (!confirm(`Remover "${nome}" do estoque?`)) return;
    await fetch(`/api/produtos/${encodeURIComponent(nome)}`, { method: "DELETE" });
    await carregarProdutos();
    return;
  }

  const acao = evento.target.dataset.acao;
  if (acao !== "aumentar" && acao !== "diminuir") return;

  const input = ticket.querySelector(".ticket__input");
  const feedback = ticket.querySelector(".ticket__feedback");
  const valor = input.value;

  const resp = await fetch(`/api/produtos/${encodeURIComponent(nome)}/${acao}`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ valor }),
  });
  const dados = await resp.json();

  mostrarFeedback(feedback, dados.mensagem || "Operação inválida.", dados.sucesso);

  if (dados.sucesso) {
    const qtdEl = ticket.querySelector(".ticket__qtd");
    qtdEl.textContent = dados.produto.quantidade;
    qtdEl.classList.remove("flash-up", "flash-down");
    void qtdEl.offsetWidth;
    qtdEl.classList.add(acao === "aumentar" ? "flash-up" : "flash-down");
    input.value = "";
  }
});

carregarProdutos();
