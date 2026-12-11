
<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&size=30&duration=3000&pause=1000&color=00E5FF&center=true&vCenter=true&width=760&lines=F.R.I.D.A.Y.+OS;Modular+AI+Assistant;Python+%7C+Gemini+API+%7C+Automation" alt="F.R.I.D.A.Y. Banner" />

<br/>

<h3>🧠 Assistente Modular com IA | CLI Engine</h3>

<p>
  <img src="https://img.shields.io/badge/Python-3.12+-00E5FF?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.12+"/>
  <img src="https://img.shields.io/badge/Google-Gemini_API-4285F4?style=for-the-badge&logo=google&logoColor=white" alt="Google Gemini API"/>
  <img src="https://img.shields.io/badge/Architecture-Modular-38BDF8?style=for-the-badge" alt="Arquitetura modular"/>
  <img src="https://img.shields.io/badge/Tests-Pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white" alt="Pytest"/>
  <img src="https://img.shields.io/badge/Lint-Ruff-D7FF64?style=for-the-badge" alt="Ruff"/>
  <img src="https://img.shields.io/badge/CI-GitHub_Actions-2088FF?style=for-the-badge&logo=githubactions&logoColor=white" alt="GitHub Actions"/>
</p>

<p>
  <a href="https://github.com/pedrogarinalves-cpu/SextaFeira/actions"><img src="https://img.shields.io/github/actions/workflow/status/pedrogarinalves-cpu/SextaFeira/ci.yml?branch=main&label=CI&logo=githubactions" alt="Status do CI"/></a>
  <a href="https://github.com/pedrogarinalves-cpu/SextaFeira"><img src="https://img.shields.io/github/last-commit/pedrogarinalves-cpu/SextaFeira?color=00E5FF" alt="Último commit"/></a>
</p>

</div>

---

## ⚡ Visão geral

A **Sexta-Feira (F.R.I.D.A.Y.)** é uma assistente modular desenvolvida em Python, com interface de linha de comando (CLI) e integração com a **API Google Gemini**. O projeto está sendo construído para reunir ferramentas de apoio ao desenvolvimento de software, produtividade e organização financeira em uma única aplicação.

A proposta é manter uma arquitetura extensível: cada módulo possui uma responsabilidade específica, enquanto o núcleo central recebe as opções do usuário e direciona a execução.

> **Estado do projeto:** versão CLI em desenvolvimento. O módulo TECH_DEVSIM já possui integração com Gemini; PRODUCTIVITY e FINANCIAL_QA estão representados no menu e ainda não possuem suas funcionalidades implementadas.

## 🧭 Módulos

| Módulo | Objetivo | Estado |
|---|---|---|
| 💻 `TECH_DEVSIM` | Copiloto de desenvolvimento com Gemini, conversa técnica e leitura de arquivos locais para análise de código | Em desenvolvimento — integração Gemini implementada |
| 🏢 `PRODUCTIVITY` | Apoio à organização de tarefas, atas e registros | Planejado |
| 💰 `FINANCIAL_QA` | Apoio a cálculos e organização financeira | Planejado |

### 💻 TECH_DEVSIM — Copiloto de desenvolvimento

O módulo utiliza o SDK `google-genai` para criar uma sessão de conversa com o modelo `gemini-2.5-flash`.

Funcionalidades presentes na implementação atual:
- Envio de mensagens para o modelo Gemini.
- Instrução de sistema direcionada a desenvolvimento de software e Python.
- Leitura de arquivos locais em UTF-8 por meio do comando `ler <caminho>`.
- Envio do conteúdo do arquivo junto à solicitação do usuário para análise.
- Tratamento de erros da API por meio de `APIError`.

A leitura de arquivos é feita localmente pelo programa. Revise os arquivos que pretende compartilhar com o modelo antes de enviá-los.

## 🏗️ Arquitetura

O fluxo atual parte da interface CLI, passa pelo núcleo de roteamento e chega ao módulo selecionado. No TECH_DEVSIM, as mensagens são encaminhadas ao cliente Gemini.

```mermaid
flowchart TD
    USER(["Usuário"])
    MAIN["src/main.py<br/>Interface CLI"]
    CORE["src/core/engenho.py<br/>Roteamento"]
    TECH["TECH_DEVSIM<br/>src/modules/tech_devsim.py"]
    GEMINI["Google Gemini API"]
    PROD["PRODUCTIVITY<br/>Planejado"]
    FIN["FINANCIAL_QA<br/>Planejado"]

    USER --> MAIN --> CORE
    CORE -->|Opção 1| TECH
    CORE -->|Opção 2| PROD
    CORE -->|Opção 3| FIN
    TECH --> GEMINI
    GEMINI --> TECH
    TECH --> CORE
    PROD --> CORE
    FIN --> CORE
    CORE --> MAIN --> USER
```

### Estrutura atual

```text
SextaFeira/
├── .github/
│   └── workflows/
│       └── ci.yml
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── core/
│   │   ├── __init__.py
│   │   └── engenho.py
│   └── modules/
│       ├── __init__.py
│       └── tech_devsim.py
├── tests/
│   └── test__agente.py
├── .env                 # Criado localmente; não versionar
├── .gitignore
├── pyproject.toml
├── requirements.txt
└── README.md
```

## 🧰 Tecnologias

- **Python 3.12:** linguagem principal.
- **Google Gen AI SDK (`google-genai`):** comunicação com a API Gemini.
- **python-dotenv:** carregamento de variáveis de ambiente.
- **Pytest:** testes automatizados.
- **Ruff:** lint e análise estática.
- **GitHub Actions:** integração contínua (CI).

## 🚀 Como executar localmente

### 1. Pré-requisitos

- Python 3.12 ou superior.
- Git.
- Uma chave de API do Google AI Studio.

### 2. Clonar o repositório

```bash
git clone https://github.com/pedrogarinalves-cpu/SextaFeira.git
cd SextaFeira
```

### 3. Criar e ativar um ambiente virtual

**Windows (PowerShell):**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Linux/macOS:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 4. Instalar as dependências

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 5. Configurar a chave Gemini

Crie um arquivo chamado `.env` na raiz do projeto:

```env
GEMINI_API_KEY=sua_chave_aqui
```

Obtenha sua chave no [Google AI Studio](https://aistudio.google.com/app/apikey).

**Segurança:** nunca coloque a chave diretamente no código, no README ou em commits. O arquivo `.env` já deve permanecer fora do Git por meio do `.gitignore`. Se uma chave for publicada acidentalmente, revogue-a e gere outra.

### 6. Iniciar a aplicação

```bash
python -m src.main
```

No menu, selecione a opção `1` para abrir o TECH_DEVSIM. Digite `sair` para retornar ao menu principal.

## 🧪 Testes e qualidade de código

Execute os testes localmente:

```bash
python -m pytest -q
```

Execute a análise do Ruff:

```bash
ruff check src tests
```

O projeto possui um workflow de **GitHub Actions** em `.github/workflows/ci.yml`. Ele é acionado em pushes e pull requests direcionados à branch `main`, configura Python 3.12, instala as dependências, executa o Ruff e roda os testes com Pytest.

Acompanhe as execuções na aba [Actions](https://github.com/pedrogarinalves-cpu/SextaFeira/actions).

## 🔐 Variáveis de ambiente

| Variável | Finalidade | Obrigatória |
|---|---|---|
| `GEMINI_API_KEY` | Autenticar as chamadas à API Gemini | Sim para iniciar o TECH_DEVSIM |

Os testes automatizados devem continuar independentes de chamadas reais à API: prefira mocks para validar comportamentos que dependem do Gemini.

## 🗺️ Roadmap

- [x] Estrutura inicial modular e interface CLI.
- [x] Roteamento entre os módulos.
- [x] Integração inicial do TECH_DEVSIM com Gemini.
- [x] Leitura de arquivos locais para análise pelo copiloto.
- [x] Pipeline CI com Ruff e Pytest.
- [ ] Ampliar a cobertura de testes unitários e mocks do SDK Gemini.
- [ ] Separar a integração Gemini em um cliente dedicado.
- [ ] Implementar memória e persistência do histórico de conversas.
- [ ] Desenvolver os módulos PRODUCTIVITY e FINANCIAL_QA.
- [ ] Avaliar uma API com FastAPI e uma interface web.

---


## 📈 Atividade de Contribuição

<div align="center">

<img src="https://github-readme-activity-graph.vercel.app/graph?username=pedrogarinalves-cpu&bg_color=020617&color=00E5FF&line=00E5FF&point=FFFFFF&area=true&hide_border=true&custom_title=Contribution%20Activity" alt="Gráfico de atividade de contribuição do GitHub" width="100%"/>

</div>

---

## 🐍 Cobra de Contribuição

<div align="center">

<img src="https://raw.githubusercontent.com/pedrogarinalves-cpu/pedrogarinalves-CPU/output/github-contribution-grid-snake-dark.svg" alt="Animação da cobra percorrendo o gráfico de contribuições do GitHub" width="100%"/>

</div>

> **Nota:** a cobra depende da execução bem-sucedida do workflow que gera o arquivo SVG na branch `output`. Se a imagem não aparecer, confira a aba [Actions do repositório de perfil](https://github.com/pedrogarinalves-cpu/pedrogarinalves-CPU/actions).

---

## 🎯 Roteiro de Aprendizagem

O roadmap abaixo representa as trilhas de estudo e evolução técnica em andamento.

```mermaid
flowchart TD
    A["Java e Programação Orientada a Objetos"] --> B["Spring Boot e APIs REST"]
    B --> C["Arquitetura de Backend e Testes"]
    C --> D["Segurança e Autenticação"]
    D --> E["Docker e Nuvem"]

    F["Python Fundamentals"] --> G["Gemini API Integration"]
    G --> H["F.R.I.D.A.Y. AI Assistant"]
    H --> I["AI Agents & LLM Applications"]

    J["Residência em TIC 55"] --> K["Programming Logic & Python"]
    K --> L["Databases & Software Projects"]

    classDef current fill:#082f49,stroke:#00e5ff,color:#ffffff;
    classDef future fill:#020617,stroke:#64748b,color:#cbd5e1;

    class A,B,F,G,H,J,K current;
    class C,D,E,I,L future;
```

<div align="center">

### ⚡ F.R.I.D.A.Y. — Building the Future, One Module at a Time.

Desenvolvido com Python, curiosidade e foco em engenharia de software.

</div>
