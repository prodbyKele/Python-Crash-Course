glossary = {
    'abteilung' : 'departmento',
    'erzählen' : 'narrar',
    'leider' : 'desafortunadamente',
    'kunden' : 'clientes',
    'ganz' : 'entero',
    'erst' : 'primero',
    'immer' : 'siempre',
    'kurs' : 'curso',
    'kellner' : 'camarero',
    'nehmen' : 'agarrar'
}

print('Glosario de palabras Aleman - Espaniol')
number = 1
for word, meaning in glossary.items():
    print(f'{number}. {word}: \n\t{meaning}')
    number += 1