import os


def gerar_estrutura_diretorios(caminho_projeto):
    for raiz, diretorios, arquivos in os.walk(caminho_projeto):
        # Obtenha o nível de profundidade para formatar a saída
        nivel = raiz.replace(caminho_projeto, '').count(os.sep)
        indentacao = ' ' * 4 * nivel
        print(f"{indentacao}{os.path.basename(raiz)}/")

        # Exibir os arquivos dentro da pasta
        sub_indentacao = ' ' * 4 * (nivel + 1)
        for arquivo in arquivos:
            print(f"{sub_indentacao}{arquivo}")


if __name__ == "__main__":
    # Caminho para o diretório raiz do projeto Django
    caminho_projeto = os.path.dirname(os.path.abspath(__file__))  # Caminho do diretório atual onde o script está
    gerar_estrutura_diretorios(caminho_projeto)
