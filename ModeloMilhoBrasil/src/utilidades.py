import os
import sys

def garantir_diretorios(caminhos):
    """Garante que os diretórios existam."""
    for caminho in caminhos:
        if not os.path.exists(caminho):
            os.makedirs(caminho)
            print(f"Diretório criado: {caminho}")

def formatar_numero_br(numero, decimais=2):
    """Formata número para o padrão brasileiro."""
    return f"{numero:,.{decimais}f}".replace(',', 'X').replace('.', ',').replace('X', '.')

def log_mensagem(mensagem, nivel="INFO"):
    """Imprime mensagem com formatação."""
    print(f"[{nivel}] {mensagem}")

def salvar_texto(conteudo, caminho):
    """Salva string em arquivo."""
    with open(caminho, 'w', encoding='utf-8') as f:
        f.write(conteudo)
    log_mensagem(f"Arquivo salvo: {caminho}")
