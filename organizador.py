
from pathlib import Path
import shutil
import logging
import re

from inteligencia import classificar_arquivo


# ==========================================
# CONFIGURAÇÕES
# ==========================================

BASE = Path(__file__).resolve().parent

LOGS = BASE / "logs"
LOGS.mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    filename=LOGS / "organizacao.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8"
)


# ==========================================
# CATEGORIAS POR EXTENSÃO
# ==========================================

EXTENSOES = {
    # Documentos
    ".pdf": "Documentos",
    ".doc": "Documentos",
    ".docx": "Documentos",
    ".txt": "Documentos",
    ".odt": "Documentos",

    # Imagens
    ".jpg": "Imagens",
    ".jpeg": "Imagens",
    ".png": "Imagens",
    ".gif": "Imagens",
    ".webp": "Imagens",
    ".bmp": "Imagens",
    ".svg": "Imagens",

    # Planilhas
    ".xlsx": "Planilhas",
    ".xls": "Planilhas",
    ".csv": "Planilhas",
    ".ods": "Planilhas",

    # Apresentações
    ".ppt": "Apresentacoes",
    ".pptx": "Apresentacoes",

    # Programação
    ".py": "Programacao",
    ".html": "Programacao",
    ".css": "Programacao",
    ".js": "Programacao",
    ".java": "Programacao",
    ".cpp": "Programacao",
    ".c": "Programacao",
    ".json": "Programacao",

    # Áudio
    ".mp3": "Midia",
    ".wav": "Midia",
    ".ogg": "Midia",
    ".flac": "Midia",

    # Vídeo
    ".mp4": "Midia",
    ".avi": "Midia",
    ".mkv": "Midia",
    ".mov": "Midia",

    # Compactados
    ".zip": "Compactados",
    ".rar": "Compactados",
    ".7z": "Compactados",

    # Executáveis
    ".exe": "Executaveis",
    ".msi": "Executaveis"
}


# ==========================================
# FUNÇÕES AUXILIARES
# ==========================================

def limpar_nome(nome):
    """Remove caracteres inválidos de nomes de arquivos e pastas."""

    nome = str(nome).strip()

    nome = re.sub(r'[<>:"/\\|?*]', "_", nome)

    nome = re.sub(r"\s+", " ", nome)

    return nome[:100] or "Sem nome"


def evitar_repeticao(caminho):
    """Evita substituir arquivos que já existem."""

    caminho = Path(caminho)

    contador = 1

    while caminho.exists():

        novo_nome = (
            f"{caminho.stem}_{contador}"
            f"{caminho.suffix}"
        )

        caminho = caminho.with_name(novo_nome)

        contador += 1

    return caminho


def extrair_texto(arquivo):
    """Extrai texto de arquivos PDF, DOCX e TXT."""

    arquivo = Path(arquivo)

    try:

        extensao = arquivo.suffix.lower()

        if extensao == ".txt":

            return arquivo.read_text(
                encoding="utf-8",
                errors="ignore"
            )

        elif extensao == ".pdf":

            from pypdf import PdfReader

            leitor = PdfReader(str(arquivo))

            texto = ""

            for pagina in leitor.pages[:10]:

                texto += pagina.extract_text() or ""

            return texto[:12000]

        elif extensao == ".docx":

            from docx import Document

            documento = Document(str(arquivo))

            texto = "\n".join(
                paragrafo.text
                for paragrafo in documento.paragraphs
            )

            return texto[:12000]

    except Exception as erro:

        logging.error(
            f"Erro ao extrair texto de {arquivo.name}: {erro}"
        )

        print(f"[AVISO] Não foi possível ler {arquivo.name}: {erro}")

    return ""


# ==========================================
# ORGANIZADOR PRINCIPAL
# ==========================================

def organizar_arquivos(entrada, dry_run=True, usar_ia=True):

    entrada = Path(entrada).expanduser().resolve()

    # Verifica se a pasta existe
    if not entrada.exists() or not entrada.is_dir():

        print("[ERRO] Pasta inválida!")

        return

    # Evita organizar pastas críticas
    if entrada == Path(entrada.anchor):

        print("[ERRO] Não organize a raiz do disco!")

        return

    destino = entrada / "Organizados"

    # Busca somente arquivos diretamente na pasta selecionada
    arquivos = [
        arquivo
        for arquivo in entrada.iterdir()
        if arquivo.is_file()
    ]

    if not arquivos:

        print("[AVISO] Nenhum arquivo encontrado.")

        return

    print("\n" + "=" * 50)
    print("SMART ORGANIZER AI")
    print("=" * 50)

    print(f"\nArquivos encontrados: {len(arquivos)}")

    organizados = 0
    ignorados = 0
    erros = 0

    # ======================================
    # ANÁLISE DE CADA ARQUIVO
    # ======================================

    for arquivo in arquivos:

        try:

            print(f"\nAnalisando: {arquivo.name}")

            extensao = arquivo.suffix.lower()

            categoria = EXTENSOES.get(
                extensao,
                "Outros"
            )

            subcategoria = "Geral"

            nome_sugerido = ""

            # ==================================
            # CLASSIFICAÇÃO COM GEMINI
            # ==================================

            if usar_ia and extensao in {
                ".pdf",
                ".docx",
                ".txt"
            }:

                print("[IA] Analisando conteúdo...")

                conteudo = extrair_texto(arquivo)

                if conteudo.strip():

                    resultado = classificar_arquivo(
                        arquivo.name,
                        conteudo
                    )

                    if not isinstance(resultado, dict):
                        raise ValueError(
                            "A IA retornou um resultado inválido."
                        )

                    confianca = float(
                        resultado.get("confianca", 0)
                    )

                    if confianca >= 0.70:

                        categoria = limpar_nome(
                            resultado.get(
                                "categoria",
                                categoria
                            )
                        )

                        subcategoria = limpar_nome(
                            resultado.get(
                                "subcategoria",
                                "Geral"
                            )
                        )

                        nome_sugerido = limpar_nome(
                            resultado.get(
                                "nome_sugerido",
                                ""
                            )
                        )

                    else:

                        subcategoria = "Revisar"

                        print(
                            "[IA] Baixa confiança. "
                            "Arquivo encaminhado para revisão."
                        )

                else:

                    subcategoria = "Revisar"

                    print(
                        "[IA] Não foi possível extrair o conteúdo."
                    )

            # ==================================
            # DEFINIÇÃO DO DESTINO
            # ==================================

            pasta_final = (
                destino /
                limpar_nome(categoria) /
                limpar_nome(subcategoria)
            )

            nome_final = nome_sugerido or arquivo.stem

            caminho_final = (
                pasta_final /
                f"{limpar_nome(nome_final)}{extensao}"
            )

            caminho_final = evitar_repeticao(
                caminho_final
            )

            # ==================================
            # SIMULAÇÃO OU MOVIMENTAÇÃO
            # ==================================

            if dry_run:

                print(
                    f"[SIMULAÇÃO] {arquivo.name} "
                    f"-> {caminho_final}"
                )

            else:

                pasta_final.mkdir(
                    parents=True,
                    exist_ok=True
                )

                shutil.move(
                    str(arquivo),
                    str(caminho_final)
                )

                logging.info(
                    f"{arquivo.name} -> {caminho_final}"
                )

                print(
                    f"[OK] Organizado: {arquivo.name}"
                )

            organizados += 1

        except Exception as erro:

            erros += 1

            logging.exception(
                f"Erro ao organizar {arquivo.name}"
            )

            print(
                f"[ERRO] {arquivo.name}: {erro}"
            )

    # ======================================
    # RELATÓRIO FINAL
    # ======================================

    print("\n" + "=" * 50)
    print("RELATÓRIO DA ORGANIZAÇÃO")
    print("=" * 50)

    print(f"Arquivos processados: {organizados}")
    print(f"Arquivos ignorados: {ignorados}")
    print(f"Erros encontrados: {erros}")

    if dry_run:

        print(
            "\nSimulação concluída. "
            "Nenhum arquivo foi movimentado."
        )

    else:

        print("\nOrganização concluída!")
        print(f"Arquivos organizados em: {destino}")

    print("=" * 50)
