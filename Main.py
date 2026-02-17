from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional
import uuid

app = FastAPI()

estoque = []

class Produto(BaseModel):

    id: Optional[str] = None

    nome: str

    preco: float

    descricao: str

class ProdutoID(BaseModel):

    nome: Optional[str] = None

    preco: Optional[float] = None

    descricao: Optional[str] = None

# Listar estoque:
@app.get("/produtos")
def listar_itens():

    return estoque


# Adicionar itens
@app.post("/produtos")
def adicionar_itens(item: Produto):

    item.id = str(uuid.uuid4())[:8]

    estoque.append(item)

    return item


# Atualizar dados dos Itens
@app.patch("/produtos/{numero_id}")
def atualizacao_parcial(numero_id: str, atualizacao: ProdutoID):

    for item in estoque:
        if item.id == numero_id:

            if atualizacao.nome is not None:
                item.nome = atualizacao.nome

            if atualizacao.preco is not None:
                item.preco = atualizacao.preco

            if atualizacao.descricao is not None:
                item.descricao = atualizacao.descricao

            return {"mensagem": "Atualizado com sucesso!", "produto": item}

    return {"mensagem": "nenhum item foi encontrado"}

# Deletar itens
@app.delete("/produtos/{numero_id}")
def delete_item(numero_id: str):

    for item in estoque:

        if item.id == numero_id:

            estoque.remove(item)

            return {"mensagem": "Item removido com sucesso"}

    return {"mensagem": "item não encontrado"}