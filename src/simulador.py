import os
import shutil
from pathlib import Path
import csv
import random
import time

#constante que aponta para o diretorio de teste 
CAMINHO_TESTE = Path("/tmp/fim_teste")
ARQUIVO_LOG = Path("/tmp/fim_ataques.csv")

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

def simular_ataques(qtd_eventos: int, intervalo: float) -> None:
    """ Simula atividades maliciosas

    Args:
        qtd_eventos : Quantos arquivos serão modificados
        intervalo : intervalo entre modificações

    """

    # Confirma que o diretorio para o ataque esta criado
    if not CAMINHO_TESTE.exists():
        print("O ambiente não está preparado!")
        return
    
    # Pega todos os arquivos .txt e ordena eles
    arquivos = sorted(CAMINHO_TESTE.glob("*.txt"))
    
    # Certifica que existem arquivos no diretorio que vai ocorrer o ataque
    if not arquivos:
        print("Arquivos inexistentes")
        return 
    
    # Pega o menor valor entre quantidade de ataques e quantidade de arquivos 
    total = min(qtd_eventos, len(arquivos))
    # Sorteia quais arquivos vão ser atacados
    alvos = random.sample(arquivos, total)

    # Abre o arquivo fim_ataques.csv garante que ele esta em branco e criado e chama ele de log_file
    with ARQUIVO_LOG.open("w", newline="", encoding="utf-8") as log_file:
        escritor = csv.writer(log_file, delimiter=";")
        escritor.writerow(["evento_id", "timestamp", "arquivo", "tipo_alteracao"])

        # Loop que vai rodar os ataques nos arquivos selecionados
        for idx, alvo in enumerate(alvos, start=1):
            time.sleep(intervalo)
            # Vai ser usado pra medir quanto tempo demorou para o monitor detectar o ataque
            agora = time.time()

            # Simula o atacante adulterando um arquivo importante 
            if idx % 2 == 1:
                tipo = "conteudo"
                with alvo.open("a", encoding="utf-8") as f:
                    f.write("alterado\n")
            # Simula alteração de permissão em um arquivo
            else:
                tipo = "permissao"
                os.chmod(alvo, 0o777)
            
            escritor.writerow([idx, f"{agora:.6f}", str(alvo), tipo])
            log_file.flush()
