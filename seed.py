
from app import create_app, db
from app.models import Produto
from decimal import Decimal

app = create_app()

produtos = [
    # MESAS
    {
        "nome": "Mesa Redonda",
        "descricao": "Mesa redonda ideal para festas, aniversários e eventos.",
        "preco": Decimal("80.00"),
        "categoria": "Mesas",
        "imagem": "mesaredonda.jpg"
    },
    {
        "nome": "Mesa Retangular",
        "descricao": "Mesa retangular para acomodação dos convidados.",
        "preco": Decimal("90.00"),
        "categoria": "Mesas",
        "imagem": "mesaretangular.jpg"
    },
    {
        "nome": "Mesa de Bolo",
        "descricao": "Mesa especial para bolo, doces e decoração da festa.",
        "preco": Decimal("70.00"),
        "categoria": "Mesas",
        "imagem": "mesadebolo.jpeg"
    },

    # CADEIRAS
    {
        "nome": "Cadeira Tiffany",
        "descricao": "Cadeira elegante para casamentos, aniversários e eventos.",
        "preco": Decimal("15.00"),
        "categoria": "Cadeiras",
        "imagem": "cadeiratiffany.jpg"
    },
    {
        "nome": "Cadeira de Plástico",
        "descricao": "Cadeira prática para eventos de diversos tipos.",
        "preco": Decimal("8.00"),
        "categoria": "Cadeiras",
        "imagem": "cadeiradeplastico.jpg"
    },
    {
        "nome": "Cadeira Decorativa",
        "descricao": "Cadeira para complementar a decoração do evento.",
        "preco": Decimal("20.00"),
        "categoria": "Cadeiras",
        "imagem": "cadeiradecorativa.jpg"
    },

    # DECORAÇÃO
    {
        "nome": "Arco de Balões",
        "descricao": "Arco de balões para decoração de festas e aniversários.",
        "preco": Decimal("120.00"),
        "categoria": "Decoração",
        "imagem": "arcodecorativo.jpg"
    },
    {
        "nome": "Painel Decorativo",
        "descricao": "Painel para compor o cenário principal da festa.",
        "preco": Decimal("150.00"),
        "categoria": "Decoração",
        "imagem": "paineldecorativo.jpg"
    },
    {
        "nome": "Mesa Decorada",
        "descricao": "Mesa decorada para complementar a decoração da sua festa.",
        "preco": Decimal("180.00"),
        "categoria": "Decoração",
        "imagem": "decoracaomesa.jpg"
    },

    # BRINQUEDOS
    {
        "nome": "Piscina de Bolinhas",
        "descricao": "Diversão para as crianças durante toda a festa.",
        "preco": Decimal("50.00"),
        "categoria": "Brinquedos",
        "imagem": "foto.piscina.de.bola.jpeg"
    },
    {
        "nome": "Cama Elástica",
        "descricao": "Cama elástica de 3 metros para garantir a diversão da criançada.",
        "preco": Decimal("150.00"),
        "categoria": "Brinquedos",
        "imagem": "foto.pulapula.jpeg"
    },
    {
        "nome": "Basquete Eletrônico",
        "descricao": "Diversão e competição para animar festas e eventos.",
        "preco": Decimal("150.00"),
        "categoria": "Brinquedos",
        "imagem": "foto.basquete.jpeg"
    },
    {
        "nome": "Aero Hockey",
        "descricao": "Desafie seus amigos em partidas rápidas e cheias de emoção.",
        "preco": Decimal("150.00"),
        "categoria": "Brinquedos",
        "imagem": "foto.aerohockey.jpeg"
    },
    {
        "nome": "Totó",
        "descricao": "O clássico futebol de mesa para divertir pessoas de todas as idades.",
        "preco": Decimal("100.00"),
        "categoria": "Brinquedos",
        "imagem": "foto.toto.jpeg"
    }
]


with app.app_context():
    cadastrados = 0

    for dados in produtos:
        produto_existente = Produto.query.filter_by(
            nome=dados["nome"]
        ).first()

        if not produto_existente:
            produto = Produto(**dados)
            db.session.add(produto)
            cadastrados += 1

    db.session.commit()

    print(f"{cadastrados} produtos cadastrados com sucesso!")
    print(f"Total de produtos no banco: {Produto.query.count()}")
