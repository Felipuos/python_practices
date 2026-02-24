
# palavra a ser adivinhado
palavra = "rola"

# contagem de caracteres 
caracteres = len(palavra)

# cencura do carctere
# cencura da palavra
cencura = "_" * caracteres

# transformar o texto em lista
lista_texto = list(cencura)



while True: 
        
        letra = input("me diga uma letra: ")

        if len(letra) > 1:
            print ("eu disse uma letra")

        else:             
            
            # letra para ser acertada
          
            # posicao da letra no palavra
                posicao = palavra.find(letra)

            # mudar a letra na posicao 
                lista_texto[posicao] = letra

            # transformar lista em texto dnv
                novo_texto = "".join(lista_texto)

            # posicao da letra dentro da palavra
                quanto_falta = novo_texto.count('_')


                if posicao == -1:

                    print("voce erro tente novamente")

                elif posicao > -1 and quanto_falta == 0:

                    print ("voce achou uma letra")

                    print(f"voce achou uma letra {novo_texto}")


                    print (f"agora faltam {quanto_falta}")
                    break

                elif posicao > -1 :

                    print ("voce achou uma letra")

                    print(f"voce achou uma letra {novo_texto}")

                    print (f"agora faltam {quanto_falta}")

                

                



            # print(posicao + 1)
