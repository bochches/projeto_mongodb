"""ETL: lê os CSVs TSV do PPORTAL, limpa e carrega no MongoDB."""
from pathlib import Path
import math
import pandas as pd
from pymongo import MongoClient, UpdateOne
from config import MONGO_URI, DB_NAME, DATA_DIR

BASE = Path(__file__).resolve().parents[1]
DADOS = BASE / DATA_DIR

def ler(nome):
    return pd.read_csv(DADOS / nome, sep="\t", encoding="utf-8", low_memory=False)

def limpo(valor):
    if pd.isna(valor):
        return None
    if hasattr(valor, "item"):
        valor = valor.item()
    if isinstance(valor, float) and not math.isfinite(valor):
        return None
    return valor

def registros(df):
    return [{k: limpo(v) for k, v in row.items()} for row in df.to_dict("records")]

def int_ou_none(v):
    try:
        return int(float(v)) if v is not None else None
    except (ValueError, TypeError):
        return None

client = MongoClient(MONGO_URI)
db = client[DB_NAME]

# 1) Tabelas de relacionamento: livro -> autores, gêneros e avaliações.
rel_aut = ler("goodreads_works_authors.csv")
rel_gen = ler("goodreads_works_genres.csv")
rel_rev = ler("goodreads_works_reviews.csv")
map_aut = rel_aut.groupby("work_id")["author_id"].apply(lambda s: [int(x) for x in s.dropna()]).to_dict()
map_gen = rel_gen.groupby("work_id")["genre_id"].apply(lambda s: [int(x) for x in s.dropna()]).to_dict()
map_rev = rel_rev.groupby("work_id")["review_id"].apply(lambda s: [int(x) for x in s.dropna()]).to_dict()

# 2) Livros (Goodreads): IDs originais são preservados como _id.
livros_df = ler("goodreads_works.csv")
livros = []
for r in registros(livros_df):
    oid = int_ou_none(r.pop("id"))
    if oid is None: continue
    r["_id"] = oid
    r["titulo"] = r.pop("title", "") or "Sem título"
    r["autores_ids"] = map_aut.get(oid, [])
    r["generos_ids"] = map_gen.get(oid, [])
    r["avaliacoes_ids"] = map_rev.get(oid, [])
    r["ano_publicacao"] = int_ou_none(r.get("publication_year"))
    r["numero_paginas"] = int_ou_none(r.get("num_pages"))
    r["nota_media"] = limpo(r.get("average_rating"))
    r["quantidade_notas"] = int_ou_none(r.get("ratings_count")) or 0
    livros.append(r)

# 3) Autores, gêneros e avaliações.
autores = []
for r in registros(ler("goodreads_authors.csv")):
    oid = int_ou_none(r.pop("id"))
    if oid is not None:
        r["_id"] = oid; r["nome"] = r.pop("name", "") or "Nome não informado"; autores.append(r)

generos = []
for r in registros(ler("goodreads_genres.csv")):
    oid = int_ou_none(r.pop("genre_id"))
    if oid is not None:
        r["_id"] = oid; r["genero"] = r.pop("genre", "") or "Não informado"; generos.append(r)

avaliacoes = []
for r in registros(ler("goodreads_reviews.csv")):
    oid = int_ou_none(r.pop("id"))
    if oid is not None:
        r["_id"] = oid; r["nota"] = int_ou_none(r.get("rating")) or 0; avaliacoes.append(r)

# 4) Catálogo bibliográfico amplo: BLPL enriquecido com links da tabela preliminar.
blpl = ler("digital_library_BLPL.csv")
pre = ler("digital_library_preliminary.csv")
pre = pre.drop_duplicates(subset=["original_id"], keep="first")
catalogo_df = blpl.merge(pre, on="original_id", how="left")
catalogo = []
for r in registros(catalogo_df):
    oid = r.get("original_id")
    if not oid: continue
    doc = {"_id": str(oid), "titulo": r.get("work_title") or "Sem título",
           "autores": r.get("work_authors"), "ano_publicacao": int_ou_none(r.get("work_publication_year")),
           "categoria": r.get("work_category"), "genero": r.get("work_genre"),
           "arquivo_disponivel": r.get("file_available"), "link_download": r.get("download_link"),
           "fonte_dados": r.get("data_source")}
    catalogo.append(doc)

# Substitui os documentos; reexecutar o ETL não duplica registros.
for nome, docs in [("livros", livros), ("autores", autores), ("generos", generos), ("avaliacoes", avaliacoes), ("catalogo_obras", catalogo)]:
    if docs:
        db[nome].delete_many({})
        db[nome].insert_many(docs, ordered=False)
    print(f"{nome}: {len(docs):,} documentos carregados")

print("Carga concluída.")
client.close()
