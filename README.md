# SmartOrganizer AI 📁🤖

**Organização inteligente de arquivos utilizando Python e Inteligência Artificial.**

O SmartOrganizer AI é um projeto desenvolvido em Python que automatiza a organização de arquivos em pastas e subpastas, utilizando identificação por extensão e inteligência artificial para analisar e classificar documentos.

A proposta é tornar a organização de arquivos mais rápida, prática e inteligente, reduzindo a necessidade de classificação manual.

## ✨ Funcionalidades

- **Organização automática:** identifica e organiza arquivos em categorias.
- **Classificação por extensão:** reconhece diferentes formatos de documentos, imagens, planilhas, vídeos, áudios e arquivos de programação.
- **Integração com Gemini AI:** utiliza a API do Google Gemini para analisar o conteúdo de documentos compatíveis.
- **Criação de pastas:** cria automaticamente categorias e subcategorias.
- **Renomeação inteligente:** sugere nomes para arquivos com base no conteúdo analisado pela IA.
- **Prevenção de duplicatas:** evita sobrescrever arquivos com nomes repetidos.
- **Registro de atividades:** mantém logs das operações realizadas.
- **Seleção de diretório:** permite ao usuário escolher qual pasta deseja organizar.

## 🛠️ Tecnologias utilizadas

| Tecnologia | Aplicação |
|---|---|
| Python | Linguagem principal |
| Google Gemini API | Análise e classificação inteligente |
| pathlib | Manipulação de diretórios e caminhos |
| shutil | Movimentação de arquivos |
| logging | Registro de atividades |
| python-dotenv | Gerenciamento de variáveis de ambiente |
| PyPDF | Extração de texto de PDFs |
| python-docx | Leitura de documentos DOCX |

## 📂 Estrutura do projeto

```text
SmartOrganizeAI/
│
├── main.py
├── organizador.py
├── inteligencia.py
├── .env
├── .gitignore
├── requirements.txt
│
└── logs/
```

> O arquivo `.env` é utilizado localmente para armazenar a chave da API e não deve ser publicado no GitHub.

## ⚙️ Instalação

### 1. Clone o repositório

```bash
git clone https://github.com/paesarantes/SmartOrganizeAI.git
```

### 2. Entre na pasta do projeto

```bash
cd SmartOrganizeAI
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

### 4. Configure a API do Gemini

Crie um arquivo `.env` na raiz do projeto:

```env
GEMINI_API_KEY=sua_chave_api
GEMINI_MODEL=gemini-2.5-flash
```

Substitua `sua_chave_api` pela sua chave obtida no [Google AI Studio](https://aistudio.google.com/api-keys).

**Importante:** nunca compartilhe sua chave de API
