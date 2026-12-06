"""Consultas analíticas MongoDB para a base PPORTAL."""
from pymongo import MongoClient
from config import MONGO_URI, DB_NAME

client = MongoClient(MONGO_URI)
db = client[DB_NAME]

consultas = [
("1. Dez livros mais bem avaliados (com pelo menos 5 notas)", db.livros.aggregate([
    {"$match": {"nota_media": {"$ne": None}, "quantidade_notas": {"$gte": 5}}},
    {"$sort": {"nota_media": -1, "quantidade_notas": -1}}, {"$limit": 10},
    {"$project": {"titulo": 1, "nota_media": 1, "quantidade_notas": 1}}])),
("2. Autores com maior quantidade de livros", db.livros.aggregate([
    {"$unwind": "$autores_ids"}, {"$group": {"_id": "$autores_ids", "total_livros": {"$sum": 1}}},
    {"$lookup": {"from": "autores", "localField": "_id", "foreignField": "_id", "as": "autor"}},
    {"$unwind": "$autor"}, {"$sort": {"total_livros": -1}}, {"$limit": 10},
    {"$project": {"nome": "$autor.nome", "total_livros": 1}}])),
("3. Gêneros mais frequentes", db.livros.aggregate([
    {"$unwind": "$generos_ids"}, {"$group": {"_id": "$generos_ids", "total_livros": {"$sum": 1}}},
    {"$lookup": {"from": "generos", "localField": "_id", "foreignField": "_id", "as": "genero"}},
    {"$unwind": "$genero"}, {"$sort": {"total_livros": -1}}, {"$limit": 10},
    {"$project": {"genero": "$genero.genero", "supergenero": "$genero.supergenre", "total_livros": 1}}])),
("4. Livros com maior número de avaliações vinculadas", db.livros.aggregate([
    {"$project": {"titulo": 1, "total_avaliacoes": {"$size": {"$ifNull": ["$avaliacoes_ids", []]}}}},
    {"$sort": {"total_avaliacoes": -1}}, {"$limit": 10}])),
("5. Média das notas por gênero", db.livros.aggregate([
    {"$unwind": "$generos_ids"}, {"$unwind": "$avaliacoes_ids"},
    {"$lookup": {"from": "avaliacoes", "localField": "avaliacoes_ids", "foreignField": "_id", "as": "av"}},
    {"$unwind": "$av"}, {"$group": {"_id": "$generos_ids", "media": {"$avg": "$av.nota"}, "total": {"$sum": 1}}},
    {"$lookup": {"from": "generos", "localField": "_id", "foreignField": "_id", "as": "g"}},
    {"$unwind": "$g"}, {"$sort": {"media": -1}},
    {"$project": {"_id": 0, "genero": "$g.genero", "media_notas": {"$round": ["$media", 2]}, "total_avaliacoes": "$total"}}])),
("6. Quantidade de livros por ano de publicação", db.livros.aggregate([
    {"$match": {"ano_publicacao": {"$ne": None}}},
    {"$group": {"_id": "$ano_publicacao", "total": {"$sum": 1}}}, {"$sort": {"_id": 1}}, {"$limit": 30}])),
("7. Editoras com mais livros", db.livros.aggregate([
    {"$match": {"publisher": {"$nin": [None, "", "Unknown"]}}},
    {"$group": {"_id": "$publisher", "total_livros": {"$sum": 1}}},
    {"$sort": {"total_livros": -1}}, {"$limit": 10}])),
("8. Distribuição das notas das avaliações", db.avaliacoes.aggregate([
    {"$group": {"_id": "$nota", "quantidade": {"$sum": 1}}}, {"$sort": {"_id": 1}}])),
("9. Obras do catálogo por categoria", db.catalogo_obras.aggregate([
    {"$group": {"_id": "$categoria", "total_obras": {"$sum": 1}}},
    {"$sort": {"total_obras": -1}}, {"$limit": 15}])),
("10. Obras do catálogo com arquivo disponível", db.catalogo_obras.aggregate([
    {"$group": {"_id": "$arquivo_disponivel", "total": {"$sum": 1}}}, {"$sort": {"_id": -1}}]))
]

for titulo, cursor in consultas:
    print("\n" + "=" * 75 + "\n" + titulo + "\n" + "=" * 75)
    for doc in cursor:
        print(doc)

client.close()
