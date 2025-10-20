# Sistema de Avaliação Contínua
# Permita que o usuário digite notas enquanto desejar (perguntando se quer continuar).
# Ao final, exiba a média geral e quantas notas foram informadas.
soma = 0
quantidade = 0

while True:
    nota = float(input("digite a nota: "))
    soma += nota
    quantidade += 1

continuar = input("deseja digita outra nota?(sim ou não): ").lower()
if continuar != "sim":
    loopbreak 

media = soma / quantidade
print(f"foram informadas {quantidade} notas: ")
print(f"media geral: {media:.2f}")