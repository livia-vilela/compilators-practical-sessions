import re

txt = "Viver é acalentar sonhos e esperanças, fazendo da fé a nossa inpiração maior. É buscar nas pequenas coisas, um grande motivo para ser feliz"

#Exercise 1
dreams = re.search("sonhos", txt)

if dreams:
    print("PERFEITO! Tivemos um match no teste")
    print("O primeiro sonhos foi encontrado na posição ", dreams.start())

#Exercise 2
finishIn_as = re.findall("[a-zA-Zç]*as", txt)

print("Matches: ", finishIn_as)
print("Quantidade: ", len(finishIn_as))

#Exercise 3
changeWords = re.sub("maior | grande", "surreal", txt)

print(changeWords)

#Exercise 4
for match in re.finditer("inspiração", txt):
    print(match.span())

#Exercise 5
for match in re.finditer("[a-zA-Zçã]{9,}", txt):
    print(match.group())
    
#Exercise 6
brokenStrings = re.split("[.,]", txt)
print(brokenStrings)

#Exercise 7
findAccent = re.findall(r"\b\w*[éÉ]\w*\b", txt)
print(findAccent)

#Exercise 8
textLenght = re.findall(r"\b\w+\b", txt)
print(len(textLenght))