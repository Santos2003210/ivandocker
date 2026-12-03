import webbrowser as ivan # Declaracion de como se llama la variable y biblioteca webbroser para abrir la pagina.

url: str = 'https://es.wikipedia.org/wiki/Wikipedia:Portada'  #direccion de la pagina para poder abrirla.

count = 15 #Numero de veces que abrira la pagina.


for _ in range(count): #Senrtencia de for lo cual es un bucle encargado que repite determinado de veces.
    ivan.open(url) #Encargado de abrir la pagina
