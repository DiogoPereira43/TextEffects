#!/usr/bin/env python3
import os
import subprocess
import sys
import time

#!
#Projeto Python 5091

"""
Projeto de Python para a UC 5091 do curso TEGRSI08
O programa compreende um menu interactivo que permite visualizar diferentes efeitos sobre as palavras inseridas ao o inicializar. 
(c) 2025 Diogo Pereira, June Pinto
"""


def main():
    while True:
    #1. Exibir opções do menu
        clear_screen()
        exibir_menu()

    #2. Ler opção utilizador
        opcao=input("  OPCÃO>").strip().upper()

    #3. Analisar e executar a opção introduzida

        if opcao == '1':
            clear_screen()
            efeito1(listaPalavras)
            pause()
        elif opcao == '2':
            clear_screen()
            efeito2(listaPalavras)
            pause()
        elif opcao == '3':
            clear_screen()
            efeito3(listaPalavras)
            pause()
        elif opcao == '4':
            clear_screen()
            efeito4(listaPalavras)
            pause()
        elif opcao == '5':
            clear_screen()
            efeito5(" ".join(listaPalavras)) # Junta o tudo numa só unica string com espaços.
            pause()
        elif opcao == '6':
            clear_screen()
            efeito6(" ".join(listaPalavras), intervalo) # Junta o tudo numa só unica string com espaços.
            pause()
        elif opcao == "T":
            clear_screen()
            for efeito in [efeito1, efeito2, efeito3]: #Listamos todos os efeitos que existem no programa, basta actualizar aqui
                efeito(listaPalavras) #executa por ordem cada um dos da lista.
                pause()
                clear_screen()
            input("Visualizou todos os efeitos, pressione ENTER para continuar...")
        elif opcao == "E":
            exit()
        else:
            print ("Opção inválida, tente novamente")
            pause()


def clear_screen():
    if os.name == 'posix':
        subprocess.run(['clear'])
    elif os.name == 'nt':
        subprocess.run(['cls'], shell = True)
 
def pause():
    input("Pressione ENTER para continuar...")

def exibir_menu(): #Para garantir que fica como pedido, contei os caracteres para criar um resultado visual idêntico
    print('*'*52)
    print('*' + ' '*50 + '*')
    print('*' + ' '*2 + 'EFEITO' + ' '*42+'*')
    print('*' + ' '*50 + '*')
    print('*' + ' '*4 + '1 - Diagonal Esquerda' + ' '*25+'*')
    print('*' + ' '*4 + '2 - Diagonal Direita, Texto Invertido' + ' '*9+'*')
    print('*' + ' '*4 + '3 - Diagonais Cruzadas' + ' '*24+'*')
    print('*' + ' '*4 + '4 – Diagonal Direita, Palavras Ordem Inversa' + ' '*2+'*')
    print('*' + ' '*4 + '5 - Em V' + ' '*38+'*')
    print('*' + ' '*4 + '6 - Deslizante' + ' '*32+'*')
    print('*' + ' '*4 + 'T - Todos' + ' '*37+'*')
    print('*' + ' '*4 + 'E - Encerrar' + ' '*34+'*')
    print('*' + ' '*50 + '*')
    print('*'*52)
    print('')

listaPalavras = ["José", "Mourinho", "Apelido"]

#inverte a ordem das letras da palavra
def inverteP (palavra):
    return palavra[::-1] #usamos um slice com passo invertido (-1) para retornar uma palavra em que as letras são contadas do fim para o início

#Efeito 1 - imprimir da esquerda para a direita
def efeito1 (listaPalavras):
    avanco = 0 #o espaço de avanco para nao sobrepor as palavras, começa no 0 
    for palavra in listaPalavras:
        for i in range (len(palavra)): #conta o nº de letras na palavra, será o nº de linhas a repetir e o nº de espaços a imprimir
            print (" "*(i+avanco) + palavra[i]) #em cada linha, imprime a letra correspondente da palavra, e o nº de espaços equivalente ao nº da linha (i) mais o avanço (se existir), assim conseguimos imprimir na diagonal
        print () #imprime o espaco vazio entre ambas as palavras quando acaba a anterior
        avanco = avanco + len(palavra) #adiciona ao avanço o tamanho da palavra depois de a imprimir e 1 do espaço em branco, para a proxima começar depois de esta acabar.

#Efeito 2 - imprimir da direita para a esquerda com texto invertido (adaptamos do anterior) 
def efeito2 (listaPalavras):
    avanco = 0
    listaInvertida= list(reversed(listaPalavras)) #usamos primeiro a função reversed do python para inverter a ordem das palavras na lista
    for palavra in listaInvertida: #calculamos o avanco maximo inicial, soma da len de todas as palavras
        avanco = avanco + len(palavra) +1 #somamos ainda o espalo em branco 
    for palavra in listaInvertida:
        palavra=inverteP(palavra) #depois, usamos a função inverteP, definida por nós, para inverter a ordem das letras de cada palavra
        for i in range (len(palavra)):
            print (" "*(avanco-i) + palavra[i]) #em vez de somar, ao avanco e subtraido o nº da posicao atual
        print () 
        avanco = avanco - len(palavra) - 1 #quando acaba uma palavra, subtraimos esse valor ao avanco e 1 do espaço em branco

#Efeito 3 - imprimir as palavras em diagonais cruzadas.
def efeito3(listaPalavras):
    concatenacao = " ".join(listaPalavras) #para ser mais fácil achar o meio, onde vai cruzar, concatenamos todas as palavras da lista num unico string, separadas por " " que também fazem parte do que é pedido
    tamanho = len(concatenacao) #achamos o tamanho total da string concatenada. 
    Ndivisores = round((len(listaPalavras))/2) 

    for i in range(tamanho): #por cada letra na concatenacao, é o processo habitual mas como calculámos o tamanho escusamos de usar o len(concatenacao) de novo
        if i == tamanho // 2: #se for a do meio
            print(" " * (i) + concatenacao[i]) #imprime os espaços correspondentes a metade do tamanho, mais a letra do meio
        elif i < tamanho // 2:#se for até ao meio
            print(" " * (i) + concatenacao[i] + " " * (tamanho - 2*i - Ndivisores) + concatenacao[i]) #imprime espaços equivalentes à posição, a letra em si, e no meio o tamanho menos os espaços que tiraríamos em ambos os lados mais os dos divisor (nao imprimimos espaços vazios depois da ultima letra)
        else:
            j = tamanho - i #para simplificar, calculamos aqui o espaço que vai reduzindo no início da palavra após o meio
            print(" " * j + concatenacao[i] + " " * (tamanho - 2*j - Ndivisores) + concatenacao[i]) #os espaços do meio sao calculados como anteriormente. 


#Efeito 4 - Diagonal Direita, Palavras por Ordem Inversa...
def efeito4 (listaPalavras):
    avanco = 0
    listaInvertida= list(reversed(listaPalavras)) #usamos primeiro a função reversed do python para inverter a ordem das palavras na lista
    for palavra in listaInvertida: #calculamos o avanco maximo inicial, soma da len de todas as palavras
        avanco = avanco + len(palavra) +1 #somamos ainda o espalo em branco 
    for palavra in listaInvertida:
        for i in range (len(palavra)):
            print (" "*(avanco-i) + palavra[i]) #em vez de somar, ao avanco e subtraido o nº da posicao atual
        print () 
        avanco = avanco - len(palavra) - 1 #quando acaba uma palavra, subtraimos esse valor ao avanco e 1 do espaço em branco


# Efeito 5 - formato em V
def efeito5(palavra):
    tamanho_palavra = len(palavra)
    
    for i in range(tamanho_palavra):  # Fazemos um ciclo for para cada indice da palavra
        letra_esquerda = palavra[i] # Imprime uma letra da palavra, do indice correspondente
        letra_direita = palavra[::-1][i] # Imprime uma letra da palavra invertida, do indice correspondente

        espacos_esquerda = i # Número de espaços antes da letra da "esquerda"
                            #Para cada nova letra, tem de haver 1 espaço anterior que vai acrescentando á medida do contador 'i'
                            #Serve para empurrar a letra esquerda

        espacos_entre = (tamanho_palavra - i) * 2 #Usamos a variavel "tamanho" porque temos de saber o tamanho das palavras no calculo
                                            #À medida que indice aumenta (linha a linha), o valor dos espaços vai diminuindo porque estamos a subtrair com o tamanho da palavra.
                                            #Multiplica por 2 para que os espaços fiquem simétricos para formar o "V"

        print(" " * espacos_esquerda + letra_esquerda + " " * espacos_entre + letra_direita)
                                            #Multiplicamos o espaço pelo valor de "espacos_esquerda", depois acrescentamos a letra esquerda
                                            #"Espacos_entre" começa grande e vai diminuindo em cada nova linha.
                                            #Isto Garante que as duas letras vão-se aproximando até se encontrarem.


# Efeito 6 - texto deslizante
        
intervalo = 0.5

def efeito6(palavra, intervalo):
    tapete = " " * 40 + palavra # Variavél para criar a nossa string, importnate para slicing.
    posicao = 0
    
    while True:  # Para criar um ciclo infinito

        posicao = posicao + 1 # O contador da formula para faezr o deslizamento
                                # Avança uma posição cada loop
        
                #ISTO È SLICING!
        deslizamento = tapete[posicao : posicao + 40]  #Vai buscar da posição 0 até ao fim da largura, e vai aumentando 1 a cada loop.
                                                        #Isto é slicing de uma string, porque "i:i" é a sintaxe que faz isso
                                                        #Cada vez que posicao aumenta, a “janela” que se mostra anda 1 carácter para a direita.
                                                        #Isto é o que cria a ilusão de movimento
                                                        #Como a string da varievel "tapete" é grande e cheia de espaços, a palavra “entra” do lado direito, “viaja” pelo ecrã e “sai” pela esquerda.
                                                        #EXEMPLO: posicao começa em 0
                                                        #deslizamento = tapete[0 : 40] → mostra os primeiros 40 caracteres
                                                        #Depois posicao = 1, então tapete[1 : 41] → mostra caracteres de 1 a 41
                                                        #Depois posicao = 2, então tapete[2 : 42] → por ai fora...

        if sys.platform == "win32":              # Este bloco limpa o ecrã antes de mostrar a próxima letra.
            subprocess.run(["cls"], shell=True)  # No Windows, usa o comando cls
        else:
            subprocess.run(["clear"])            # Em Linux/macOS, usa clear
        
        print(deslizamento)                      # Mostra o efeito

        time.sleep(intervalo)                    # Pausa o programa durante um intervalo de segundos


        if posicao > len(tapete):                # Aqui fazemos uma verificação para saber se já estamos no fim do texto.
            posicao = 0                          # Se o valor da posição for maior que 40, volta ao início. ISTO PERMITE O LOOP INFINITO.


# Chamar o script na terminal
if __name__ == "__main__":
    nome_script = sys.argv[1:]  # [1:] Serve para especificar as palavras a seguir ao "efeitos.py" para buscar o input do utilizador na consola.

    if "-i" in nome_script:
        posicao_do_menos_i = nome_script.index("-i")             # Se estiver, procura a posição dele apartir da função .index
        intervalo = float(nome_script[posicao_do_menos_i + 1])   # Depois apanha o número a seguir do -i "0.3" e converte de int para para float(...)
        del nome_script[posicao_do_menos_i:posicao_do_menos_i+2] # Agora retira o "-1" e o valor "float" do print (Granda back-to-back)

    listaPalavras = nome_script #Especificar que a variavel correponde ao que é posto no terminal
    main()