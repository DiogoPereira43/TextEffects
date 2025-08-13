import os
import sys

#funcao listar diretorios 
def listar_diretorio(caminho, prefixo=''): #vamos precisar de chamar recursivamente esta funcao, com o prefixo do avanço e relação entre ficheiros de cada linha impressa. Por esse motivo, definimos a partida um prefixo com valor nulo.
    itens = os.listdir(caminho) #com a funcao list.dir criamos uma lista com os conteudos de cada pasta, iremos começar pela maior, mais proxima da raiz.
    total = len(itens) #obtemos a quantidade de elementos dentro da pasta, para depois podermos fazer um ciclo "for"

    for i in range(total): #por cada um dos elementos da pasta identificados
        nome = itens[i] #obtemos o nome desse elemento
        caminho_completo = os.path.join(caminho, nome) #e identificamos, para o caso de ser uma pasta, o caminho completo até ao mesmo 

        if i == total - 1: #se for o ultimo elemento de um dado conjunto
            simbolo = '└── ' #essa ramificação da arvore acaba, então temos este simbolo de fecho. 
            novo_prefixo = prefixo + '    ' #somamos ainda assim o espaço em branco para garantir a continuidade ao chamar de forma recursiva caso este ultimo elemento seja uma pasta.
        else:
            simbolo = '├── ' #se nao for o ultimo elemento do conjunto, a linha vertical deve continuar para baixo.
            novo_prefixo = prefixo + '│   ' #damos o espaçamento adicional mais a continuidade da linha que estávamos a desenhar, para lhe dar continuidade caso surjam pastas dentro deste conjunto.

        linha = prefixo + simbolo + nome #contactenamos o prefixo que nos dá o espaçamento à esquerda e completa outras linhas se necessário com o simbolo que completa a arvore antes de cada elemento.
        print(linha) #imprimimos o resultado dessa concatenação

        if os.path.isdir(caminho_completo): #a funcao os.path.isdir identifica se o caminho em causa corresponde a uma pasta. Caso seja, após imprimir, a função é chamada recursivamente para listar o seu conteúdo.
            listar_diretorio(caminho_completo, novo_prefixo) #chamamos recursivamente a função listar directório, com o caminho desta pasta e o prefixo já atualizado com o espaço e desenho para desenhar a sua posição na árvore correctamente.

def main():
    if len(sys.argv) > 1: #ao ser iniciado, verificamos se foi dado algum argumento, se sim,,  é esse o caminho da pasta a listar.
        raiz = sys.argv[1]
    else:
        raiz = '.' #caso contrário, assumimos que é a pasta onde está o ficheiro em si.

    print(raiz) #imprimimos primeiro o caminho (se existir), depois começaremos a desenhar a arvore de ficheiros. 
    listar_diretorio(raiz) #de seguida chamamos a função listar_diretorio.

if __name__ == '__main__':
    main()