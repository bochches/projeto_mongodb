"""Criação de índices e comparação simples com explain()."""
from pymongo import MongoClient
from config import MONGO_URI, DB_NAME

client = MongoClient(MONGO_URI)
db = client[DB_NAME]

indices = {
    "livros": [("titulo", 1), ("ano_publicacao", 1), ("nota_media", -1), ("autores_ids", 1), ("generos_ids", 1)],
    "autores": [("nome", 1)],
    "generos": [("genero", 1)],
    "avaliacoes": [("nota", 1), ("review_language", 1)],
    "catalogo_obras": [("titulo", 1), ("categoria", 1), ("ano_publicacao", 1)]
}
for colecao, campos in indices.items():
    for campo, ordem in campos:
        nome = db[colecao].create_index([(campo, ordem)])
        print(f"Índice criado: {colecao}.{campo} -> {nome}")

consulta = {"ano_publicacao": {"$gte": 1900, "$lte": 2000}}
print("\nPlano de execução da consulta por ano:")
print(db.livros.find(consulta).explain("executionStats"))
client.close()
