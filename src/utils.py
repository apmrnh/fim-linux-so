import hashlib
from pathlib import Path
import stat

def calcular_hash(caminho: Path) -> str:
    """Calcula hash de um arquivo

        Args:
            caminho: arquivo escolhido para calcular o hash

        Return:
            Hash do arquivo

    """
    # Lê o arquivo em binario
    with caminho.open("rb") as f:
        # Aplica o calculo do sha256 no arquivo (resultado em binario)
        digest = hashlib.file_digest(f, "sha256")
        # Transforma o hash de binario pra hexadecimal e retorna
        return digest.hexdigest()

def obter_permissoes(caminho: Path) -> str:
    """Obtem permissoes de um arquivo

        Args:
            caminho: arquivo escolhido para verificar suas permissoes

        Return:
            Permissoes do arquivo

    """
    # Garante metadado de permissoes e tipo do arquivo via inode
    modo = caminho.stat().st_mode
    # Filtra apenas permissoes do arquivo
    permissoes = stat.S_IMODE(modo)
    # Retorna a permissao que o arquivo tem em octal
    return f"{permissoes:03o}" 