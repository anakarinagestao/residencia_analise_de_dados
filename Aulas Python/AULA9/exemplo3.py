times = ('Flamengo','Vasco','Botafogo','Fluminense','América','Serrano')
#Ordem crescente 
#print(sorted(times)) 
#Ordem inversa dos elementos
#print(tuple(reversed(times)))
#ordem decrescente
print(sorted(times, reverse=True))

times2 = (
    (1,'Flamengo'),
    (2,'Vasco'),
    (3,'Botafogo'),
    (4,'Fluminense'),
    (5,'América'),
    (6,'Serrano'))

print(sorted(times2, key=lambda time:time[1], reverse=False))