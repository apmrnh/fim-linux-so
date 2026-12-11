import hashlib
from pathlib import Path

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
