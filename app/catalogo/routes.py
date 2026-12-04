from flask import render_template, request, current_app
from app.catalogo import catalogo_bp
from app.models import Produto


@catalogo_bp.get('/')
def listar_produtos():
    categoria = request.args.get('categoria', '')
    busca = request.args.get('busca', '')

    consulta = Produto.query.filter_by(ativo=True)

    if categoria:
        consulta = consulta.filter_by(categoria=categoria)

    if busca:
        consulta = consulta.filter(
            Produto.nome.ilike(f'%{busca}%')
        )

    produtos = consulta.order_by(Produto.nome).all()

    current_app.logger.debug(
        'Catálogo acessado: %s produtos encontrados',
        len(produtos)
    )

    return render_template(
        'catalogo/catalogo.html',
        produtos=produtos,
        categoria_selecionada=categoria,
        busca=busca
    )


@catalogo_bp.get('/<int:id>')
def detalhe_produto(id):
    produto = Produto.query.filter_by(id=id, ativo=True).first_or_404()

    current_app.logger.debug(
        'Detalhes do produto acessados: %s',
        produto.nome
    )

    return render_template(
        'catalogo/detalhe.html',
        produto=produto
    )