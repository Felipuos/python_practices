import random
import string





# print("Diga um numero de 1 a 20")

# # gerar numero inteiro aleatorio

print ('utilize o "d" para separar a quantidade de dados do dado. EXPL: 1d20, 2d8 etc....')

dado = input("dado: ").replace("d",",")


numero = random.randint(dado)

 # adivinhe o numero
while True: 
    adivinhe = int(input ("adivinhe o numero: ")) 


    if numero == adivinhe:
         print("acertou")
         print(numero)
         break
    elif numero > adivinhe:
         print("errou, o numero e maior que esse")
    elif numero < adivinhe:
         print("errou, o numero e menor que esse")


# gerar dados de RPG

    

# gerar senha aleatoria

# simbulos = string.punctuation
# letras_e_numeros = string.hexdigits
# senha = ''.join(random.choice(letras_e_numeros) for _ in range(50))
# print (senha)

