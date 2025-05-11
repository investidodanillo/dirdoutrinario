import os

def mostrar_estrutura_diretorios(caminho_base, prefixo=''):
    """
    Mostra recursivamente a estrutura de diretórios e arquivos do projeto.

    :param caminho_base: Caminho base do diretório (ex: onde está o manage.py)
    :param prefixo: Usado para identação recursiva (não é necessário informar)
    """
    try:
        for item in sorted(os.listdir(caminho_base)):
            caminho_completo = os.path.join(caminho_base, item)
            if os.path.isdir(caminho_completo):
                print(f"{prefixo}📁 {item}/")
                mostrar_estrutura_diretorios(caminho_completo, prefixo + '    ')
            else:
                print(f"{prefixo}📄 {item}")
    except PermissionError:
        print(f"{prefixo}🚫 Acesso negado: {caminho_base}")