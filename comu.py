"""
Codi comú als parsers de les diferents fonts d'acudits

Els parser.py s'executen des del seu directori, per importar-lo cal afegir el directori pare al path:

    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from comu import adult
"""

import re

# Paraules senceres (\b) per no confondre "polla" amb "ampolla" o "follar" amb "follet"
PARAULES_ADULTS = re.compile(
    r"\b("
    r"sex(e|es|ual\w*|y)|cardar\w*|foll(ar|ant|at|ada|en|es|o|a|em|eu)|polla|polles|viagra"
    r"|cond[oó]n?s?|preservatius?|p[eè]nis|vagin\w*|cony|collons|orgasm\w*|porno\w*|put[ao]s?"
    r"|masturb\w*|erecci\w*|mamad\w*|prostitu\w*|cl[ií]toris|testicles?|semen|esperma\w*"
    r")\b",
    re.IGNORECASE)


def adult(text):
    """Identifiquem si el text és o no per adults"""
    return PARAULES_ADULTS.search(text) is not None


# Paraules molt freqüents que només són d'un idioma, per saber en quin està escrit un paràgraf
PARAULES_IDIOMA = {
    'ca': {'amb', 'per', 'perquè', 'però', 'això', 'aquest', 'aquesta', 'meva', 'meu', 'seva', 'seu', 'vaig', 'va',
           'em', 'et', 'hi', 'ho', 'li', 'molt', 'què', 'quan', 'tot', 'també', 'dels', 'als', 'els', 'és', 'sóc',
           'soc', 'vostè', 'cap', 'mai', 'sempre', 'ara', 'com', 'on', 'un', 'una', 'té', 'tinc', 'tens', 'alguna',
           'algú', 'aquí', 'avui', 'doncs', 'sisplau', 'endavant', 'meus', 'teu', 'teva'},
    'en': {'the', 'and', 'you', 'is', 'to', 'of', 'my', 'he', 'she', 'it', 'was', 'that', 'for', 'with', 'but',
           'what', 'your', 'are', 'have', 'they', 'this', 'when', 'be', 'his', 'her', 'so', 'were', 'from', 'in', 'we',
           'do', 'not', 'an', 'who', 'why', 'how', 'would', 'will', 'their', 'there'},
    'fr': {'je', 'tu', 'il', 'elle', 'est', 'une', 'des', 'du', 'pas', 'vous', 'mon', 'ce', 'au', 'pour', 'mais',
           'où', 'très', 'qui', 'le', 'et', 'avec', 'dans'},
    'es': {'y', 'los', 'las', 'por', 'con', 'pero', 'para', 'yo', 'está', 'muy', 'qué', 'como', 'cuando', 'usted'},
}


def punts_idioma(paragraf):
    """Quantes paraules típiques de cada idioma té el paràgraf"""
    # Separem pels apòstrofs perquè "d'un" compti com "un"
    paraules = re.findall(r"\w+", paragraf.lower())
    return {codi: sum(p in llista for p in paraules) for codi, llista in PARAULES_IDIOMA.items()}


def idioma(paragraf):
    """Idioma amb més paraules típiques al paràgraf, o None si no n'hi ha cap"""
    punts = punts_idioma(paragraf)
    millor = max(punts, key=punts.get)
    return millor if punts[millor] > 0 else None


def es_angles(paragraf):
    """El paràgraf està clarament en anglès: almenys dues paraules típiques i cap de catalana"""
    punts = punts_idioma(paragraf)
    return punts['en'] >= 2 and punts['ca'] == 0 and punts['en'] > max(punts['fr'], punts['es'])
