import time
from sites.amazon import check_amazon_price

# Lista de produtos para monitorar
produtos = [
    {"nome": "Fone JBL", "url": "URL_DO_PRODUTO", "preco_alvo": 300.00},
]

while True:
    for produto in produtos:
        preco_atual = check_amazon_price(produto["url"])
        if preco_atual is None:
            print(f"Erro ao verificar {produto['nome']}")
            continue
        if preco_atual <= produto["preco_alvo"]:
            print(f"🎉 {produto['nome']} caiu para R$ {preco_atual:.2f}!")
        else:
            print(f"{produto['nome']}: R$ {preco_atual:.2f} ainda acima do alvo.")
    time.sleep(3600)  # Espera 1 hora
