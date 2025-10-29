import requests
from bs4 import BeautifulSoup
import pandas as pd

url = 'http://books.toscrape.com/'
respuesta = requests.get(url)
soup = BeautifulSoup(respuesta.content, 'html.parser')

lista_de_libros = []
libros = soup.find_all('article', class_='product_pod')

rating_map = {
    'One': 1, 'Two': 2, 'Three': 3, 'Four': 4, 'Five': 5
}

for libro in libros:
    titulo = libro.h3.a['title']
    precio_texto = libro.find('p', class_='price_color').text
    rating_texto = libro.find('p', class_='star-rating')['class'][1]
    lista_de_libros.append({
        'Titulo': titulo,

        'Precio_Libras': float(precio_texto.replace('£', '')), 
        'Rating': rating_map.get(rating_texto, 0) 
    })
df = pd.DataFrame(lista_de_libros)
df.to_csv('libros.csv', index=False, encoding='utf-8')

print(f"Proceso completado. Se guardaron {len(lista_de_libros)} libros.")