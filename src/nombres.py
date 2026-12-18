"""Limpieza de nombres de empresas de la Secretaría de Energía."""
import re

# Sufijos societarios y de sucursal, al final del nombre
_SUFIJOS = re.compile(
    r'''[\s,\-]+(
        \(?\s*sucursal\s+argentina\s*\)?|suc\.?\s*arg\.?|
        s\.?\s*a\.?\s*p\.?\s*e\.?\s*m\.?|s\.?\s*a\.?\s*u\.?|s\.?\s*r\.?\s*l\.?|s\.?\s*a\.?\s*s\.?|
        s\.?\s*a\.?|s\.?\s*l\.?|s\.?\s*e\.?|llc|inc\.?|ltd\.?|corporation|
        de\s+servicios\s+petroleros
    )[\s.]*$''',
    re.IGNORECASE | re.VERBOSE,
)

_MINUSCULAS = {'de', 'del', 'y', 'e', 'la', 'el', 'and'}
_SIGLAS = {'ypf', 'cgc', 'enap', 'enarsa', 'edhipsa', 'jemse', 'flxs', 'oge', 'jhp', 'cri', 'apco',
           'o&g', 'm&s', 'e&p', 'lf', 'gyg', 'ez', 'ap', 'e.m.e.s.a', 'cia', 'cia.'}

# Empresas que cambiaron de nombre o aparecen escritas de varias formas
_UNIFICAR = {
    'Compañía General de Combustibles': 'CGC',
    'CGC Energia': 'CGC',
    'Vista Oil & Gas Argentina': 'Vista Energy',
    'Vista Energy Argentina': 'Vista Energy',
    'Pan American Energy (Sucursal Argentina)': 'Pan American Energy',
    'ExxonMobil Exploration Argentina': 'ExxonMobil',
    'Exxonmobil Exploration Argentina': 'ExxonMobil',
}


def _palabra(p, primera):
    bajo = p.lower()
    if bajo in _SIGLAS:
        return p.upper().replace('CIA.', 'Cía.').replace('CIA', 'Cía.')
    if bajo in _MINUSCULAS and not primera:
        return bajo
    if p.startswith('('):
        return '(' + _palabra(p[1:], primera)
    return p[:1].upper() + p[1:].lower()


def limpiar_empresa(nombre):
    """'PAN AMERICAN ENERGY (SUCURSAL ARGENTINA) LLC' -> 'Pan American Energy'."""
    n = nombre.strip()
    anterior = None
    while anterior != n:  # algunos nombres tienen dos sufijos (p. ej. "(SUCURSAL ARGENTINA) LLC")
        anterior = n
        n = _SUFIJOS.sub('', n).strip()
    n = ' '.join(_palabra(p, i == 0) for i, p in enumerate(n.split()))
    n = n.replace('Exxonmobil', 'ExxonMobil').replace('Geopark', 'GeoPark')
    return _UNIFICAR.get(n, n)
