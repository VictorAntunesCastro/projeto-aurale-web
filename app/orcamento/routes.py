"""
Rotas do módulo de Orçamentos.

    GET  /orcamento                    -> formulário de orçamento
    POST /orcamento                    -> valida, calcula e salva o orçamento
    GET  /orcamento/<protocolo>        -> resumo de um orçamento salvo
    GET  /orcamento/consultar          -> formulário de busca por protocolo
    POST /orcamento/consultar          -> redireciona para o resumo
"""

from decimal import Decimal

from flask import (
    abort,
    current_app,
    flash,
    redirect,
    render_template,
    request,
    url_for,
)

from app import db
from app.models import Produto
from app.orcamento import orcamento_bp
from app.orcamento.forms import ConsultaOrcamentoForm, OrcamentoForm
from app.orcamento.models import ItemOrcamento, Orcamento

QTD_MAXIMA_POR_ITEM = 500


def _produtos_agrupados():
    """
    Retorna (lista de produtos, dict {categoria: [produtos]}) ordenados.

    Usa só os produtos ativos, seguindo a mesma regra do catálogo
    (campo `ativo` do model Produto). Assim um item desativado não
    aparece no formulário nem pode ser enviado manualmente no POST.
    """
    produtos = (
        Produto.query.filter_by(ativo=True)
        .order_by(Produto.categoria, Produto.nome)
        .all()
    )
    agrupados = {}
    for produto in produtos:
        agrupados.setdefault(produto.categoria, []).append(produto)
    return produtos, agrupados


def _ler_itens_do_form(produtos):
    """
    Lê os checkboxes `item-<id>` e as quantidades `qtd-<id>` do formulário.

    O total é SEMPRE recalculado aqui com os preços do banco de dados;
    o valor exibido pelo JavaScript serve só como simulação para o usuário.

    Retorna (itens, erros), onde itens é uma lista de tuplas
    (produto, quantidade).
    """
    itens, erros = [], []
    for produto in produtos:
        if request.form.get(f"item-{produto.id}") is None:
            continue
        qtd_bruta = request.form.get(f"qtd-{produto.id}", "1")
        try:
            quantidade = int(qtd_bruta)
        except (TypeError, ValueError):
            erros.append(f"Quantidade inválida para {produto.nome}.")
            continue
        if not 1 <= quantidade <= QTD_MAXIMA_POR_ITEM:
            erros.append(
                f"A quantidade de {produto.nome} deve estar entre 1 e {QTD_MAXIMA_POR_ITEM}."
            )
            continue
        itens.append((produto, quantidade))

    if not itens and not erros:
        erros.append("Selecione pelo menos um item para o orçamento.")
    return itens, erros


@orcamento_bp.route("/orcamento", methods=["GET", "POST"])
def solicitar():
    form = OrcamentoForm()
    produtos, agrupados = _produtos_agrupados()
    current_app.logger.debug(
        "Orçamento: %s %s (%d produtos carregados)",
        request.method,
        request.path,
        len(produtos),
    )

    erros_itens = []
    if request.method == "POST":
        itens, erros_itens = _ler_itens_do_form(produtos)
        form_valido = form.validate_on_submit()

        if form_valido and not erros_itens:
            orcamento = Orcamento(
                protocolo=Orcamento.gerar_protocolo(),
                nome=form.nome.data.strip(),
                email=form.email.data.strip().lower(),
                telefone=form.telefone.data.strip(),
                convidados=form.convidados.data,
                tipo_evento=form.tipo_evento.data,
                data_evento=form.data_evento.data,
                observacoes=(form.observacoes.data or "").strip() or None,
            )
            total = Decimal("0")
            for produto, quantidade in itens:
                preco = Decimal(str(produto.preco))
                orcamento.itens.append(
                    ItemOrcamento(
                        produto_id=produto.id,
                        nome_produto=produto.nome,
                        preco_unitario=preco,
                        quantidade=quantidade,
                    )
                )
                total += preco * quantidade
            orcamento.valor_total = total

            try:
                db.session.add(orcamento)
                db.session.commit()
            except Exception:
                db.session.rollback()
                current_app.logger.exception("Erro ao salvar orçamento de %s", form.email.data)
                flash("Não foi possível salvar seu orçamento. Tente novamente.", "danger")
            else:
                current_app.logger.info(
                    "Orçamento %s criado: cliente=%s, itens=%d, total=R$ %.2f",
                    orcamento.protocolo,
                    orcamento.email,
                    len(itens),
                    total,
                )
                flash(
                    f"Solicitação enviada! Guarde seu protocolo: {orcamento.protocolo}",
                    "success",
                )
                return redirect(
                    url_for("orcamento.detalhe", protocolo=orcamento.protocolo)
                )
        else:
            current_app.logger.warning(
                "Orçamento inválido: erros_form=%s erros_itens=%s",
                form.errors,
                erros_itens,
            )

    return render_template(
        "orcamento/orcamento.html",
        form=form,
        agrupados=agrupados,
        erros_itens=erros_itens,
        selecionados=request.form,
    )


@orcamento_bp.route("/orcamento/consultar", methods=["GET", "POST"])
def consultar():
    form = ConsultaOrcamentoForm()
    if form.validate_on_submit():
        protocolo = form.protocolo.data.strip().upper()
        current_app.logger.debug("Consulta de orçamento pelo protocolo %s", protocolo)
        if Orcamento.query.filter_by(protocolo=protocolo).first():
            return redirect(url_for("orcamento.detalhe", protocolo=protocolo))
        current_app.logger.info("Protocolo não encontrado: %s", protocolo)
        form.protocolo.errors.append("Nenhum orçamento encontrado com esse protocolo.")
    return render_template("orcamento/consultar.html", form=form)


@orcamento_bp.route("/orcamento/<protocolo>")
def detalhe(protocolo):
    orcamento = Orcamento.query.filter_by(protocolo=protocolo.upper()).first()
    if orcamento is None:
        current_app.logger.info("Acesso a protocolo inexistente: %s", protocolo)
        abort(404)
    current_app.logger.debug("Exibindo orçamento %s", orcamento.protocolo)
    return render_template("orcamento/detalhe.html", orcamento=orcamento)


@orcamento_bp.app_template_filter("brl")
def formatar_brl(valor):
    """Filtro Jinja2: 1500 -> 'R$ 1.500,00'."""
    texto = f"{Decimal(str(valor or 0)):,.2f}"
    return "R$ " + texto.replace(",", "X").replace(".", ",").replace("X", ".")
