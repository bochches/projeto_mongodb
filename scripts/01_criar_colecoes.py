from pymongo import MongoClient
from config import MONGO_URI, DB_NAME

client = MongoClient(MONGO_URI)
db = client[DB_NAME]

# Recria as coleções para iniciar uma carga limpa.
for nome in ["livros", "autores", "generos", "avaliacoes", "catalogo_obras"]:
    if nome in db.list_collection_names():
        db.drop_collection(nome)

# Validações básicas: campos principais e tipos esperados.
validacoes = {
    "livros": {"$jsonSchema": {"bsonType": "object", "required": ["_id", "titulo"], "properties": {
        "_id": {"bsonType": ["int", "long"]}, "titulo": {"bsonType": "string"},
        "autores_ids": {"bsonType": "array"}, "generos_ids": {"bsonType": "array"},
        "avaliacoes_ids": {"bsonType": "array"}}}},
    "autores": {"$jsonSchema": {"bsonType": "object", "required": ["_id", "nome"], "properties": {
        "_id": {"bsonType": ["int", "long"]}, "nome": {"bsonType": "string"}}}},
    "generos": {"$jsonSchema": {"bsonType": "object", "required": ["_id", "genero"], "properties": {
        "_id": {"bsonType": ["int", "long"]}, "genero": {"bsonType": "string"}}}},
    "avaliacoes": {"$jsonSchema": {"bsonType": "object", "required": ["_id", "nota"], "properties": {
        "_id": {"bsonType": ["int", "long"]}, "nota": {"bsonType": ["int", "long"]}}}},
    "catalogo_obras": {"$jsonSchema": {"bsonType": "object", "required": ["_id", "titulo"], "properties": {
        "_id": {"bsonType": "string"}, "titulo": {"bsonType": "string"}}}}
}
for nome, validator in validacoes.items():
    db.create_collection(nome, validator=validator, validationLevel="moderate")

print(f"Coleções criadas no banco '{DB_NAME}': {', '.join(validacoes)}")
client.close()
