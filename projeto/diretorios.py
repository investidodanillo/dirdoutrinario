import os


def gerar_estrutura_diretorios(caminho_projeto, mostrar_ocultos=False):
    """
    Exibe a estrutura de diretórios e arquivos de um projeto, de forma hierárquica.

    :param caminho_projeto: Caminho raiz do projeto.
    :param mostrar_ocultos: Se True, também mostra arquivos e pastas ocultos (prefixados com ".").
    """
    # Garantir que o caminho seja absoluto e normalizado
    caminho_projeto = os.path.abspath(caminho_projeto)

    for raiz, diretorios, arquivos in os.walk(caminho_projeto):
        # Ordenar diretórios e arquivos para saída consistente
        diretorios.sort()
        arquivos.sort()

        # Calcular o nível de profundidade relativa ao caminho base
        nivel = raiz.replace(caminho_projeto, '').count(os.sep)
        indentacao = ' ' * 4 * nivel

        # Nome da pasta atual
        nome_pasta = os.path.basename(raiz) or "raiz"

        # Imprimir a pasta
        print(f"{indentacao}📁 {nome_pasta}/")

        sub_indentacao = ' ' * 4 * (nivel + 1)
        for arquivo in arquivos:
            if not mostrar_ocultos and arquivo.startswith('.'):
                continue
            print(f"{sub_indentacao}📄 {arquivo}")


if __name__ == "__main__":
    # Caminho base: diretório onde está este script
    caminho_projeto = os.path.dirname(os.path.abspath(__file__))
    # Subir dois níveis para chegar ao diretório DIRPROJETO
    caminho_projeto = os.path.dirname(os.path.dirname(caminho_projeto))
    gerar_estrutura_diretorios(caminho_projeto, mostrar_ocultos=False)