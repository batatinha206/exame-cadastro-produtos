
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

produtos = []
contador_id = 1


class Produto(BaseModel):
    nome: str
    categoria: str
    preco: float
    quantidade: int


@app.post("/produtos")
def cadastrar_produto(produto: Produto):
    global contador_id

    novo_produto = {
        "id": contador_id,
        "nome": produto.nome,
        "categoria": produto.categoria,
        "preco": produto.preco,
        "quantidade": produto.quantidade
    }

    produtos.append(novo_produto)
    contador_id += 1

    return novo_produto


@app.get("/produtos")
def listar_produtos():
    return produtos


@app.get("/produtos/{id}")
def consultar_produto(id: int):
    for produto in produtos:
        if produto["id"] == id:
            return produto

    raise HTTPException(status_code=404, detail="Produto não encontrado")
