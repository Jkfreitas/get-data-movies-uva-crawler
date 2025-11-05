# 🎬 Movie Crawler Pipeline  
> Um pipeline distribuído e assíncrono para coleta de dados de filmes, combinando **API + Web Scraping**, com **Celery**, **Redis** e **Python**.

---

## 🚀 Visão Geral

Este projeto implementa um **pipeline de automação para coleta de informações de filmes**, utilizando duas fontes distintas:

1. **OMDb API** → coleta dados estruturados como título, diretor, elenco, gênero e sinopse.  
2. **Metacritic** (via Selenium) → realiza **web scraping** para obter as notas dos filmes.

As tarefas são processadas de forma **paralela e distribuída** com **Celery + Redis**, otimizando tempo e desempenho.

No final, todas as informações são reunidas em um **relatório Excel (`output.xlsx`)**.

---

## 🧩 Estrutura do Projeto

```
uva-desafio-tecnico/
│
├── main.py                 # Ponto de entrada — despacha as tarefas Celery
├── celeryconfig.py         # Configuração do Celery (broker e backend Redis)
├── tasks.py                # Definição das tarefas assíncronas
│
├── services/
│   ├── omdb_client.py      # Cliente da API OMDb
│   └── metacritic_crawler.py  # Crawler Selenium para buscar notas no Metacritic
│
├── utils/
│   └── excel.py            # Manipulação dos arquivos Excel (entrada e saída)
│
├── data/
│   ├── input.xlsx          # Lista de filmes de entrada
│   └── output.xlsx         # Relatório final gerado automaticamente
│
└── requirements.txt        # Dependências do projeto
```

---

## ⚙️ Tecnologias Utilizadas

- **Python 3.11+**
- **Celery** — gerenciamento de tarefas assíncronas
- **Redis** — fila de mensagens e backend de resultados
- **Selenium** — automação de navegação e scraping
- **Requests** — consumo da API OMDb
- **OpenPyXL** — leitura e escrita de planilhas Excel
- **Flower** — dashboard para monitoramento do Celery

---

## 🧠 Funcionamento

1. O arquivo `main.py` lê uma planilha `input.xlsx` contendo uma coluna `filmes`.  
2. Para cada filme:
   - Uma task é enviada ao **Celery**, que busca os dados via OMDb e Metacritic.
3. Cada worker executa a task de forma paralela:
   - Faz a requisição à **OMDb API**
   - Abre o navegador com **Selenium** e coleta a nota no **Metacritic**
4. Os resultados são armazenados e gravados em `data/output.xlsx`.

---

## 🧰 Pré-requisitos

Antes de rodar, certifique-se de ter instalado:

- Python 3.11+
- Redis em execução local (`localhost:6379`)
- Navegador Google Chrome (para o Selenium)
- Chromedriver (instalado automaticamente via `webdriver-manager`)

---

## ▶️ Como Executar o Projeto

### 1️⃣ Crie o ambiente virtual

```bash
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac
```

### 2️⃣ Instale as dependências

```bash
pip install -r requirements.txt
```

### 3️⃣ Inicie o Redis

> Se estiver no Windows, use o WSL ou Docker para subir o Redis:

```bash
redis-server
```

### 4️⃣ Inicie o Worker Celery

```bash
python -m celery -A celeryconfig worker -l info -P solo
```

### 5️⃣ (Opcional) Inicie o monitoramento com Flower

```bash
celery -A celeryconfig flower
```

Acesse em:  
👉 [http://localhost:5555](http://localhost:5555)

### 6️⃣ Execute o pipeline

```bash
python main.py
```

---

## 📊 Resultado

Ao final da execução, o relatório `data/output.xlsx` será gerado com as seguintes colunas:

| Title | Year | Director | Cast | Genre | Metacritic_Score | Synopsis |
| ----- | ---- | -------- | ---- | ----- | ---------------- | -------- |

---

## 🧑‍💻 Autor

**Johan Kevin**  
Engenheiro da Computação | Especialista em RPA & Crawlers  
💼 [LinkedIn](https://www.linkedin.com/in/johankevindev/)

---

## 🏁 Conclusão

Este projeto demonstra uma **integração completa entre automação, scraping e processamento distribuído**, servindo como um modelo prático para pipelines modernos baseados em Python, Celery e Redis.  
A arquitetura é simples, escalável e facilmente adaptável para qualquer tipo de dado.

---
