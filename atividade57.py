# Leia idades de várias pessoas até que o usuário digite -1.
# Calcule a média das idades somente dos maiores de 18 anos.
# Se não houver maiores de idade, exiba mensagem apropriada.

idade = None
idades = []
maiores = []
contador = 0

while idade != -1:
    idade = int(input("Digite sua idade (-1 para parar) : "))
    idades.append(idade)

for i in idades:
    if i >= 18:
        maiores.append(i)
        contador += 1
    else:
        continue

if contador == 0:
    print("Nenhum maior de idade identificado!")
else:
    print(maiores)
    print(f"{round(sum(maiores) / len(maiores), 2)}")

idades.pop() # <--- Tira o último item da lista