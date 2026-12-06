# 📚 Livraria PPORTAL — Projeto MongoDB

## 1. Sobre o projeto

Este projeto tem como objetivo aplicar os conceitos de banco de dados NoSQL utilizando **MongoDB**, a partir de uma base de dados de livros em português chamada PPORTAL.

O projeto segue a estrutura das atividades anteriores do Brasileirão e da Sorveteria, trabalhando com:

- Criação e organização de coleções;
- Modelagem de dados;
- Importação e tratamento de dados (ETL);
- Consultas e agregações;
- Relacionamentos entre coleções;
- Criação e análise de índices;
- Otimização de consultas.

## 2. Tecnologias utilizadas

- Python 3.10 ou superior;
- MongoDB Community Server;
- MongoDB Compass;
- PyMongo;
- Pandas;
- VS Code.

## 3. Estrutura do projeto

```
projeto_livraria_pportal/
│
├── dados/
│   ├── digital_library_preliminary.csv
│   ├── digital_library_BLPL.csv
│   ├── digital_library_dominio.csv
│   ├── digital_library_adamastor.csv
│   ├── goodreads_works.csv
│   ├── goodreads_authors.csv
│   ├── goodreads_genres.csv
│   ├── goodreads_reviews.csv
│   └── arquivos de relacionamento
│
├── scripts/
│   ├── 01_criar_colecoes.py
│   ├── 02_etl_carga.py
│   ├── 03_questoes.py
│   └── 04_indices.py
│
├── config.py
├── requirements.txt
└── README.md
```

## 4. Instalação e configuração

### 4.1. Instalar o MongoDB

É necessário ter o MongoDB Community Server instalado e funcionando no computador.

Download oficial:

https\://www\.mongodb.com/try/download/community

Durante a instalação no Windows:

1. Selecione o pacote MSI.
2. Escolha a instalação Complete.
3. Marque a opção **Install MongoD as a Service**.
4. Mantenha a configuração padrão do serviço.
5. Finalize a instalação.

O MongoDB Compass pode ser utilizado para visualizar os bancos e as coleções.

### 4.2. Iniciar o MongoDB

No Windows:

1. Pressione `Win + R`.
2. Digite `services.msc`.
3. Procure o serviço MongoDB.
4. Verifique se está em execução.
5. Caso esteja parado, clique com o botão direito e selecione Iniciar.

A conexão padrão utilizada pelo projeto é:

```
mongodb://localhost:27017/
```

### 4.3. Abrir o projeto no VS Code

1. Extraia o arquivo ZIP do projeto.
2. Abra o VS Code.
3. Clique em **File > Open Folder**.
4. Selecione a pasta `projeto_livraria_pportal`.

É importante abrir a pasta principal do projeto, e não somente a pasta `scripts`.

### 4.4. Criar o ambiente virtual

Abra o terminal integrado do VS Code:

`Terminal > New Terminal`

Execute:

```
py -m venv venv
```

Ative o ambiente virtual:

```
.\venv\Scripts\Activate.ps1
```

Caso o PowerShell bloqueie a ativação, execute:

```
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Depois, tente ativar novamente:

```
.\venv\Scripts\Activate.ps1
```

### 4.5. Instalar as dependências

Com o ambiente virtual ativado, execute:

```
py -m pip install -r requirements.txt
```

Esse comando instala as bibliotecas necessárias para executar os scripts Python.

## 5. Configuração da conexão

No arquivo `config.py`, ficam as configurações de conexão com o MongoDB.

Exemplo:

```
MONGO_URI = "mongodb://localhost:27017/"DB_NAME = "livraria_pportal"
```

- `MONGO_URI`: endereço do servidor MongoDB.
- `DB_NAME`: nome do banco de dados utilizado pelo projeto.

O banco será criado automaticamente pelo MongoDB quando os dados forem inseridos.

## 6. Como executar o projeto

Os scripts devem ser executados na ordem apresentada abaixo.

Antes de começar, confirme que o MongoDB Server está em execução e que o ambiente virtual Python está ativado.

### Etapa 1 — Criar as coleções

Execute:

```
py scripts/01_criar_colecoes.py
```

Esse script é responsável por:

- Criar a estrutura inicial do banco;
- Criar as coleções;
- Configurar as validações dos documentos;
- Preparar o banco para receber os dados.

**Atenção:** se o script estiver configurado para excluir e recriar coleções existentes, sua execução novamente poderá apagar os dados já importados.

### Etapa 2 — Realizar a carga dos dados (ETL)

Execute:

```
py scripts/02_etl_carga.py
```

Esse script realiza o processo de ETL:

- Leitura dos arquivos CSV;
- Tratamento e limpeza dos dados;
- Conversão dos tipos de dados;
- Organização dos registros;
- Inserção dos documentos nas coleções MongoDB.

### Etapa 3 — Executar as consultas

Execute:

```
py scripts/03_questoes.py
```

Esse script reúne consultas para explorar os dados da livraria, utilizando recursos do MongoDB, como:

- $match;
- $group;
- $sort;
- $lookup;
- $unwind;
- $project;
- $avg;
- $count.

As consultas permitem analisar informações sobre livros, autores, gêneros e avaliações, conforme os dados disponíveis.

### Etapa 4 — Criar e analisar índices

Execute:

```
py scripts/04_indices.py
```

Esse script trabalha com:

- Criação de índices;
- Otimização de consultas;
- Comparação de desempenho;
- Análise de estatísticas de execução.

O objetivo é observar como os índices podem melhorar o desempenho das buscas no MongoDB.

## 7. Visualizando os dados no MongoDB Compass

Após executar os scripts, abra o MongoDB Compass.

Utilize a conexão:

```
mongodb://localhost:27017/
```

Clique em **Connect**.

Procure o banco:

```
livraria_pportal
```

Dentro dele estarão as coleções criadas pelo projeto.

É possível visualizar os documentos, consultar registros, verificar os campos e acompanhar a organização dos dados.

## 8. Principais conceitos trabalhados

| Conceito             | Aplicação no projeto                   |
| -------------------- | -------------------------------------- |
| Banco NoSQL          | Armazenamento de documentos no MongoDB |
| Collections          | Organização dos dados                  |
| Documents            | Representação dos registros            |
| ETL                  | Tratamento e importação dos CSVs       |
| Aggregation Pipeline | Consultas analíticas                   |
| $lookup              | Relacionamento entre coleções          |
| Índices              | Otimização de buscas                   |
| JSON Schema          | Validação dos documentos               |

## 9. Possíveis análises

Com os dados disponíveis, o projeto permite desenvolver análises como:

1. Quais são os livros mais bem avaliados?
2. Quais autores possuem mais obras cadastradas?
3. Quais gêneros literários aparecem com maior frequência?
4. Quais livros possuem mais avaliações?
5. Qual é a média das avaliações por gênero?
6. Quais autores apresentam as melhores médias de avaliação?
7. Como as publicações estão distribuídas por ano?
8. Quais livros estão associados a mais de um gênero?
9. Quais autores possuem mais de uma obra cadastrada?
10. Como estão distribuídas as notas das avaliações?

As consultas devem respeitar os campos efetivamente presentes nos arquivos da base.

## 10. Problemas comuns

**Erro: `ECONNREFUSED localhost:27017`**

O servidor MongoDB não está iniciado.

Solução: abra `services.msc` e inicie o serviço MongoDB.

**Erro: `ModuleNotFoundError`**

Uma biblioteca necessária não foi instalada.

Solução:

```
py -m pip install -r requirements.txt
```

**Erro: arquivo CSV não encontrado**

Verifique se a pasta `dados` está no local correto e se os nomes dos arquivos correspondem aos utilizados nos scripts.

**Erro ao executar scripts**

Confira se o terminal está aberto na pasta principal do projeto e se o ambiente virtual está ativado.

## 11. Ordem resumida de execução

Depois de instalar e configurar tudo, a sequência principal é:

```
# Instalar dependências
py -m pip install -r requirements.txt

# Criar coleções
py scripts/01_criar_colecoes.py

# Importar e tratar os dados
py scripts/02_etl_carga.py

# Executar consultas
py scripts/03_questoes.py

# Criar e analisar índices
py scripts/04_indices.py
```

## 12. Resultado esperado

Ao finalizar todas as etapas, teremos um banco de dados MongoDB estruturado com informações de livros em português, autores, gêneros e avaliações.

O projeto demonstra, na prática, como trabalhar com bancos de dados NoSQL, realizar importações de grandes volumes de dados, construir consultas analíticas e melhorar o desempenho por meio de índices.

---

**Projeto acadêmico — Banco de Dados NoSQL | MongoDB**
