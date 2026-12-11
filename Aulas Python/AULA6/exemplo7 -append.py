frutas = ["morrango", "tangerina", "abacaxi", "uva"]

frutas = frutas + ["carambola"]
frutas.append("laranja") #adiciona um elemento no final da lista
frutas.insert(0,"banana") #adiciona um elemento na posição 1 da lista, no caso na posição que colocar
frutas.append(input("Digite uma fruta:")) #adiciona um elemento no final da lista, o elemento é digitado pelo usuário       
frutas.remove("uva") #remove um elemento da lista, no caso a uva
fruta.pop() #remove o último elemento da lista,como se fosse ctrl x
del frutas[0] #remove o elemento da posição 0 da lista, no caso a banana
print(frutas)

