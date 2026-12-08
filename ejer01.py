"""Ejercicio de gestión de palabras clave con una consulta histórica experimental."""

from pathlib import Path
from urllib.parse import parse_qs, urlparse

from bs4 import BeautifulSoup
import requests

import db
from models import Keyword

KEYWORDS_FILE = Path('keywords.txt')


class RankingUnavailable(Exception):
    """La búsqueda no permite determinar una posición fiable."""


def agregar_keywords(keyword):
    keyword = keyword.strip().lower()
    if not keyword:
        return False
    with KEYWORDS_FILE.open('a', encoding='utf-8') as archivo:
        archivo.write(keyword + '\n')
    return True


def mostrar_keywords():
    if not KEYWORDS_FILE.exists():
        return []
    with KEYWORDS_FILE.open(encoding='utf-8') as archivo:
        return [linea.strip() for linea in archivo if linea.strip()]


def carga_keywords():
    agregadas = 0
    for texto in mostrar_keywords():
        agregadas += Keyword(texto.lower()).save()
    return agregadas


def _hostname(url):
    parsed = urlparse(url if '://' in url else 'https://' + url)
    return (parsed.hostname or '').lower().rstrip('.')


def comprueba_keywords(keyword, dominio):
    """Consulta experimental: no representa una posición SEO verificada."""
    dominio = _hostname(dominio)
    if not keyword.strip() or not dominio:
        raise ValueError('Introduce una palabra clave y un dominio válidos.')
    try:
        response = requests.get('https://www.google.com/search',
                                params={'q': keyword.strip()}, timeout=10)
        response.raise_for_status()
    except requests.RequestException as exc:
        raise RankingUnavailable('No se pudo completar la consulta.') from exc

    soup = BeautifulSoup(response.text, 'html.parser')
    principal = soup.find('div', id='main')
    if principal is None:
        raise RankingUnavailable('La página de resultados no tiene el formato esperado.')
    resultados = principal.select('div.ZINbbc.xpd.O9g5cc.uUPGi')
    if not resultados:
        raise RankingUnavailable('No se reconocieron resultados con el formato antiguo.')

    enlaces = []
    for resultado in resultados:
        enlace = resultado.find('a', href=True)
        if not enlace:
            continue
        url = enlace['href']
        if url.startswith('/url?'):
            url = parse_qs(urlparse(url).query).get('q', [''])[0]
        if url.startswith(('http://', 'https://')):
            enlaces.append(url)
    if not enlaces:
        raise RankingUnavailable('No se pudieron interpretar los enlaces de resultados.')
    for posicion, url in enumerate(enlaces, 1):
        host = _hostname(url)
        if host == dominio or host.endswith('.' + dominio):
            return posicion
    return None


def main():
    db.Base.metadata.create_all(db.engine)
    while True:
        opcion = input('\n[1] Añadir palabra clave\n[2] Importar a SQLite\n'
                       '[3] Mostrar palabras guardadas\n'
                       '[4] Consulta experimental de posición\n[0] Salir\n> ').strip()
        if opcion == '0':
            print('Hasta pronto.')
            break
        if opcion == '1':
            if agregar_keywords(input('Palabra clave: ')):
                print('Palabra guardada en keywords.txt.')
            else:
                print('La palabra clave no puede estar vacía.')
        elif opcion == '2':
            print(f'Importadas: {carga_keywords()}.')
        elif opcion == '3':
            palabras = mostrar_keywords()
            if not palabras:
                print('No hay palabras guardadas en el archivo.')
            for numero, palabra in enumerate(palabras, 1):
                print(f'{numero}. {palabra}')
        elif opcion == '4':
            keyword = input('Palabra clave: ')
            dominio = input('Dominio: ')
            print('Consulta experimental: el resultado puede no reflejar el ranking real.')
            try:
                posicion = comprueba_keywords(keyword, dominio)
                if posicion is None:
                    print('Dominio no encontrado entre los enlaces reconocidos.')
                else:
                    print(f'Posición entre enlaces reconocidos: {posicion}.')
            except (ValueError, RankingUnavailable) as exc:
                print(f'Consulta no disponible: {exc}')
        else:
            print('Opción no válida.')


if __name__ == '__main__':
    main()
