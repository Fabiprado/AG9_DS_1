nomes = ["Ana", "Bruno", "Carlos"]
nomes[1]= "Bruno"
idade = [18, 20, 22]
precos= [10.5, 8,99, 15,0]
situacao= [True, False, True]
alunos = []
notas= [7, 7.5, 8.5, 9]

for nome in nomes:
    print(nome)

for i in range(len(nomes)):
    print(nomes[i])

for notas in notas:
    print(notas)

nomes.remove("Carlos")
print(nomes)

nomes.append("Carlos")
print(nomes)

nomes.insert(1, "Carlos")
print(nomes)

print("Ana" in nomes)
print("Daniela" in nomes)

if 7 in notas:
    print("Existe nota igual a 7.0 na lista")



