# Roadmap: Dados para Machine Learning, Deep Learning e LLMs

**Objetivo final:** ser capaz de projetar e construir um pipeline de dados completo — desde a coleta bruta até o pré-processamento em escala — no padrão usado para treinar modelos tipo GPT-5/6.

---

## Visão geral das fases

```
1. Fundamentos de dados
2. Coleta / Aquisição de dados
3. Armazenamento (SQL, NoSQL, Data Lakes)
4. Pré-processamento clássico (ML tabular)
5. Pré-processamento para Deep Learning (imagem, áudio, vídeo)
6. Pipelines de dados em escala (Big Data)
7. Pipelines de dados para LLMs (o "GPT pipeline")
8. Orquestração, MLOps e produção
9. Projeto final: pipeline estilo GPT
```

---

## Fase 1 — Fundamentos de dados

Antes de pipelines, domine a base:

- **Estatística e probabilidade**: distribuições, correlação, viés amostral
- **Tipos de dados**: estruturado, semi-estruturado, não-estruturado
- **SQL avançado**: joins, window functions, CTEs, otimização de query
- **Python para dados**: `pandas`, `numpy`, `polars` (mais rápido que pandas para datasets grandes)
- **Formatos de arquivo**: CSV, JSON, Parquet, Avro, ORC — entenda por que Parquet domina em ML (colunar, compressão, schema)

**Prática:** refaça os exercícios de SQL/window functions que já vimos, e pratique EDA em datasets do Kaggle usando `pandas` e `polars`.

---

## Fase 2 — Coleta e aquisição de dados

Como os dados chegam até você:

- **APIs**: REST, GraphQL, autenticação (OAuth, API keys), paginação, rate limiting
- **Web scraping**: `BeautifulSoup`, `Scrapy`, `Playwright`/`Selenium` para conteúdo dinâmico
- **Bancos de dados existentes**: extração via SQL, CDC (Change Data Capture) com ferramentas como Debezium
- **Streaming em tempo real**: Kafka, Kinesis, Pub/Sub — dados que chegam continuamente (logs, eventos, sensores)
- **Datasets públicos**: Common Crawl, Wikipedia dumps, Hugging Face Datasets, LAION (imagens), The Pile
- **Crowdsourcing e anotação**: Label Studio, Amazon Mechanical Turk, Scale AI — importante para dados supervisionados

**Especificamente para LLMs**: a maior parte do texto vem de **Common Crawl** (bilhões de páginas web), complementado por livros, código (GitHub), papers, Wikipedia, e cada vez mais dados sintéticos gerados por outros modelos.

---

## Fase 3 — Armazenamento

Já cobrimos isso, mas resumindo o que entra no roadmap:

| Camada | Ferramentas | Uso em ML |
|---|---|---|
| Relacional | Postgres, MySQL, BigQuery | Dados de negócio, features tabulares |
| NoSQL | MongoDB, Cassandra | Dados semi-estruturados, alta escala |
| Vetorial | Pinecone, pgvector, Milvus | Embeddings, RAG |
| Data Lake | S3, GCS + Parquet | Armazenamento bruto e barato de tudo |
| Lakehouse | Delta Lake, Iceberg | ACID + escala de data lake |

**Aprenda:** diferença entre **Data Lake** (dados brutos, schema-on-read) e **Data Warehouse** (dados tratados, schema-on-write), e o conceito de **Lakehouse** que une os dois — é a arquitetura padrão hoje para treinar modelos grandes.

---

## Fase 4 — Pré-processamento clássico (dados tabulares)

Base de ML "tradicional":

- **Limpeza**: valores faltantes (imputação, remoção), outliers, duplicatas, inconsistências
- **Encoding**: one-hot, label encoding, target encoding, embeddings para variáveis categóricas de alta cardinalidade
- **Normalização/Padronização**: min-max scaling, z-score, robust scaling
- **Feature engineering**: criação de features derivadas, binning, interações
- **Balanceamento de classes**: SMOTE, undersampling, class weights
- **Data leakage**: entenda como evitar (ex: usar `TimeSeriesSplit` em vez de `train_test_split` aleatório para dados temporais)
- **Ferramentas**: `scikit-learn` (`Pipeline`, `ColumnTransformer`), `feature-engine`

---

## Fase 5 — Pré-processamento para Deep Learning

Dados não-tabulares precisam de tratamento específico:

### Imagem
- Redimensionamento, normalização de pixels, data augmentation (rotação, flip, crop, color jitter)
- Ferramentas: `torchvision.transforms`, `albumentations`, `Pillow`, `OpenCV`

### Áudio
- Conversão para espectrogramas (Mel-spectrogram), resampling, normalização de volume
- Ferramentas: `librosa`, `torchaudio`

### Texto (base para NLP e LLMs)
- **Tokenização**: word-level → subword (BPE, WordPiece, SentencePiece) → é assim que LLMs modernos tokenizam
- Limpeza de texto (mas cuidado: LLMs modernos preferem texto "cru" com limpeza mínima, diferente de NLP clássico)
- Deduplicação de texto (fundamental em escala — texto duplicado prejudica o treino)

**Prática:** treine um tokenizador BPE do zero usando `tokenizers` (Hugging Face) em um corpus pequeno para entender o mecanismo por dentro.

---

## Fase 6 — Pipelines de dados em escala (Big Data)

Quando os dados não cabem na memória de uma máquina:

- **Processamento distribuído**: Apache Spark (`PySpark`) — o padrão da indústria
- **Processamento paralelo em Python puro**: `Dask`, `Ray` (Ray é usado internamente por labs de IA para pipelines de treino distribuído)
- **Formatos otimizados para leitura distribuída**: Parquet particionado, WebDataset (para deep learning em streaming)
- **Orquestração de pipelines**: Apache Airflow, Dagster, Prefect — agendam e monitoram pipelines de ETL
- **Processamento de streaming**: Spark Structured Streaming, Flink
- **Data versioning**: DVC, LakeFS — versionar datasets como se fossem código

**Conceito-chave:** MapReduce e processamento distribuído — entenda como um job é dividido em milhares de máquinas processando fatias dos dados em paralelo.

---

## Fase 7 — Pipelines de dados para LLMs ("o pipeline estilo GPT")

Aqui é onde tudo se junta na escala de um modelo de linguagem grande. O pipeline real (usado por OpenAI, Anthropic, Meta etc.) segue aproximadamente estes estágios:

### 7.1 Coleta massiva
- Crawling da web (Common Crawl processa ~250 bilhões de páginas)
- Ingestão de fontes licenciadas, código, livros, papers

### 7.2 Extração e limpeza
- Extração de texto de HTML bruto (remover tags, boilerplate, menus)
- Filtros de qualidade heurísticos (comprimento, proporção de símbolos, idioma)
- Ferramentas reais: `trafilatura`, `justext`, pipeline do CCNet (usado para treinar LLaMA)

### 7.3 Deduplicação em escala massiva
- Deduplicação exata (hashing) e aproximada (MinHash + LSH) para remover documentos quase-duplicados
- Fundamental: sem isso, o modelo memoriza repetições e desperdiça compute

### 7.4 Filtragem de qualidade e segurança
- Classificadores de qualidade (treinados para prever "esse texto parece bom o suficiente para treino?")
- Filtros de conteúdo tóxico/PII (dados pessoais são removidos ou mascarados)
- Filtros de idioma

### 7.5 Tokenização em escala
- Treino do tokenizador (BPE/SentencePiece) sobre uma amostra representativa
- Tokenização de todo o corpus, convertendo texto em sequências de IDs

### 7.6 Empacotamento (packing) e formatação
- Concatenar documentos tokenizados em blocos de tamanho fixo (ex: sequências de 4096, 8192, 128k tokens)
- Shuffling em escala para evitar ordem enviesada
- Conversão para formato de treino eficiente: **WebDataset**, `tfrecord`, ou shards binários customizados

### 7.7 Dados sintéticos e curadoria de mistura ("data mixture")
- Modelos atuais usam dados sintéticos gerados por outros LLMs para complementar dados escassos (código, raciocínio, matemática)
- Definição da proporção entre fontes (web, código, livros, dados sintéticos) — chamada de "data mixture" ou "data recipe"

### 7.8 Fine-tuning e RLHF (pipeline pós-treino)
- SFT (Supervised Fine-Tuning): pares pergunta-resposta curados
- RLHF/DPO: dados de preferência humana (respostas comparadas em pares)
- Pipelines de anotação humana em escala

**Leituras recomendadas para essa fase**: papers do "The Pile", "FineWeb" (Hugging Face), "LLaMA" (seção de dados), "GPT-3" (seção 2.2 sobre dados).

---

## Fase 8 — Orquestração, MLOps e produção

Fechando o ciclo, do dado ao modelo em produção:

- **Feature stores**: Feast, Tecton — servir features consistentes entre treino e produção
- **Versionamento de dados e modelos**: DVC, MLflow, Weights & Biases
- **CI/CD para ML**: testes de dados (Great Expectations, Pandera), testes de modelo
- **Monitoramento**: drift de dados, drift de modelo, qualidade em produção
- **Ferramentas de orquestração ponta a ponta**: Kubeflow, Airflow + Spark + MLflow juntos

---

## Fase 9 — Projeto final: pipeline estilo GPT

Ao final do roadmap, o projeto que consolida tudo:

**Construir um pipeline (em escala reduzida, mas com a arquitetura real) que:**

1. Coleta dados brutos (ex: um subset do Common Crawl ou C4/FineWeb via Hugging Face)
2. Extrai e limpa o texto (remove boilerplate HTML, filtros heurísticos de qualidade)
3. Deduplica com MinHash + LSH
4. Filtra idioma e conteúdo indesejado
5. Treina um tokenizador BPE customizado
6. Tokeniza o corpus inteiro
7. Empacota em shards (WebDataset ou tfrecord) prontos para um `DataLoader` distribuído
8. Alimenta um script de treino (mesmo que um modelo pequeno tipo GPT-2 nanoGPT, para validar o pipeline)

Esse projeto usa exatamente os mesmos conceitos e ferramentas (em escala menor) que times como os da OpenAI/Anthropic usam para preparar dados de treino de modelos de fronteira — a diferença é só a escala (petabytes vs. gigabytes) e o número de máquinas.

---

## Ordem sugerida de estudo (cronograma aproximado)

| Semanas | Foco |
|---|---|
| 1–2 | Fase 1 (fundamentos) + Fase 3 (armazenamento) |
| 3–4 | Fase 2 (coleta) + Fase 4 (pré-processamento clássico) |
| 5–6 | Fase 5 (pré-processamento DL: imagem/áudio/texto) |
| 7–9 | Fase 6 (Spark, Dask, Ray, Airflow) |
| 10–13 | Fase 7 (pipeline de dados para LLMs) — a mais densa |
| 14 | Fase 8 (MLOps) |
| 15+ | Fase 9 (projeto final) |

---

## Quer que eu aprofunde algum ponto agora?

Posso pegar qualquer fase e transformar em um mini-curso com exemplos de código — por exemplo, montar o pipeline de deduplicação com MinHash, ou construir um tokenizador BPE do zero em Python.