import os
import shutil
from pathlib import Path

#constante que aponta para o diretorio de teste 
CAMINHO_TESTE = Path("/tmp/fim_teste")

def preparar_ambiente(qtd_arquivos: int) -> None:
    """Prepara o ambiente para os testes do FIM

    Args: 
        qtd_arquivos : Quantidade de arquivos que serão monitorados
    
    """
    # Garante que o ambiente de testes está limpo sem resquicios dos testes anteriores
    if CAMINHO_TESTE.exists():
        shutil.rmtree(CAMINHO_TESTE)

    # Cria o diretorio de testes e garante que o caminho ate ele exista e evita erro caso ele ja exista
    CAMINHO_TESTE.mkdir(parents=True, exist_ok=True)

    for i in range(qtd_arquivos):
        # Cria a quantidade de arquivos que foi solicitado 
        arq = CAMINHO_TESTE / f"teste_{i:04d}.txt"

        # Garante que os arquivos tenham conteudo   
        arq.write_text(f"teste teste {i}\n", encoding="utf-8")

        # Faz com que todos os arquivos tenham as mesmas permissões
        os.chmod(arq, 0o644)
    
    print(f"Ambiente criado com sucesso! {qtd_arquivos} arquivos em {CAMINHO_TESTE}")
