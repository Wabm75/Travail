import csv
import matplotlib.pyplot as plt


# ETAPE 1 : Importation des donnees de 2008

table2008 = []

with open('donnees_2008.csv', newline='') as csvfile:
    reader = csv.reader(csvfile, delimiter=',')
    for row in reader:
        table2008.append(row)


# ETAPE 2 : Importation des donnees de 2016

table2016 = []

with open('donnees_2016.csv', newline='') as csvfile:
    reader = csv.reader(csvfile, delimiter=',')
    for row in reader:
        table2016.append(row)


# ETAPE 3 : Importation des donnees de 2021

table2021 = []

with open('donnees_2021.csv', newline='') as csvfile:
    reader = csv.reader(csvfile, delimiter=';')
    for row in reader:
        table2021.append(row)


# ETAPE 4 : Importation des donnees de 2023

table2023 = []

with open('donnees_2023.csv', newline='') as csvfile:
    reader = csv.reader(csvfile, delimiter=';')
    for row in reader:
        table2023.append(row)


# ETAPE 5 : Importation des metadonnees

metadonnees = []

with open('metadonnees_communes.csv', newline='') as csvfile:
    reader = csv.reader(csvfile, delimiter=';')
    for row in reader:
        metadonnees.append(row)


# ETAPE 6 : Suppression des descripteurs

del table2008[0]
del table2016[0]
del table2021[0]
del table2023[0]
del metadonnees[0]


# ETAPE 7 : Creation des dictionnaires

dico2008 = {}

for row in table2008:
    if row[2] == "89":
        code = row[2] + row[5]
        population = int(row[7])
        dico2008[code] = population


dico2016 = {}

for row in table2016:
    if row[2] == "89":
        code = row[2] + row[5]
        population = int(row[7])
        dico2016[code] = population


dico2021 = {}

for row in table2021:
    if row[1] == "89":
        code = row[2]
        population = int(row[3])
        dico2021[code] = population


dico2023 = {}

for row in table2023:
    if row[2] == "89":
        code = row[6]
        population = int(row[8])
        dico2023[code] = population


# ETAPE 8 : Dictionnaire des noms des communes

dico_noms = {}

for row in metadonnees:
    if row[0] == "COM":
        code = row[2]
        nom = row[3]
        dico_noms[code] = nom


# ETAPE 9 : Population d'Auxerre

annees = [2008, 2016, 2021, 2023]

auxerre = [
    dico2008["89024"],
    dico2016["89024"],
    dico2021["89024"],
    dico2023["89024"]
]

print("POPULATION D'AUXERRE")

for i in range(len(annees)):
    print(annees[i], ":", auxerre[i])

print()


# ETAPE 10 : Agglomeration immediate

communes = [
    "89024",
    "89013",
    "89263",
    "89295",
    "89346"
]

total2008 = 0
total2016 = 0
total2021 = 0
total2023 = 0

for code in communes:
    total2008 = total2008 + dico2008[code]
    total2016 = total2016 + dico2016[code]
    total2021 = total2021 + dico2021[code]
    total2023 = total2023 + dico2023[code]

agglo_immediate = [
    total2008,
    total2016,
    total2021,
    total2023
]

print("AGGLOMERATION IMMEDIATE")

for i in range(len(annees)):
    print(annees[i], ":", agglo_immediate[i])

print()


# ETAPE 11 : Agglomeration totale

communes_totales = [
    "89013", "89023", "89024", "89045",
    "89053", "89077", "89083", "89102",
    "89108", "89118", "89154", "89155",
    "89198", "89199", "89202", "89212",
    "89228", "89263", "89265", "89295",
    "89319", "89337", "89346", "89427",
    "89438", "89453", "89463", "89478",
    "89479"
]

total2008 = 0
total2016 = 0
total2021 = 0
total2023 = 0

for code in communes_totales:
    total2008 = total2008 + dico2008[code]
    total2016 = total2016 + dico2016[code]
    total2021 = total2021 + dico2021[code]
    total2023 = total2023 + dico2023[code]

agglo_totale = [
    total2008,
    total2016,
    total2021,
    total2023
]

print("AGGLOMERATION TOTALE")

for i in range(len(annees)):
    print(annees[i], ":", agglo_totale[i])

print()


# ETAPE 12 : Les 10 communes les plus peuplees

classement = []

for code in dico2023:
    classement.append([dico2023[code], code])

classement.sort(reverse=True)

top10 = classement[:10]

print("LES 10 COMMUNES LES PLUS PEUPLEES")

for row in top10:
    code = row[1]
    print(dico_noms[code], ":", row[0])

print()


# ETAPE 13 : Evolution des 10 communes

print("EVOLUTION DES 10 COMMUNES")

for row in top10:
    code = row[1]

    print(dico_noms[code])
    print("2008 :", dico2008[code])
    print("2016 :", dico2016[code])
    print("2021 :", dico2021[code])
    print("2023 :", dico2023[code])
    print()


# ETAPE 14 : Population totale de l'Yonne

total2008 = 0
total2016 = 0
total2021 = 0
total2023 = 0

for code in dico2008:
    total2008 = total2008 + dico2008[code]

for code in dico2016:
    total2016 = total2016 + dico2016[code]

for code in dico2021:
    total2021 = total2021 + dico2021[code]

for code in dico2023:
    total2023 = total2023 + dico2023[code]

yonne = [
    total2008,
    total2016,
    total2021,
    total2023
]

print("POPULATION DE L'YONNE")

for i in range(len(annees)):
    print(annees[i], ":", yonne[i])

print()


# ETAPE 15 : Calcul des pourcentages

def evolution(debut, fin):
    resultat = (fin - debut) / debut * 100
    return round(resultat, 2)


evo_auxerre = evolution(auxerre[0], auxerre[3])

evo_immediate = evolution(
    agglo_immediate[0], agglo_immediate[3]
)

evo_totale = evolution(
    agglo_totale[0], agglo_totale[3]
)

evo_yonne = evolution(yonne[0], yonne[3])

print("EVOLUTION ENTRE 2008 ET 2023")

print("Auxerre :", evo_auxerre, "%")
print("Agglomeration immediate :", evo_immediate, "%")
print("Agglomeration totale :", evo_totale, "%")
print("Yonne :", evo_yonne, "%")

print()


# ETAPE 16 : Graphique d'Auxerre

plt.figure()
plt.plot(annees, auxerre, marker="o")
plt.title("Population d'Auxerre")
plt.xlabel("Annees")
plt.ylabel("Nombre d'habitants")
plt.xticks(annees)
plt.grid()
plt.savefig("auxerre.png")


# ETAPE 17 : Graphique de l'agglomeration immediate

plt.figure()
plt.plot(annees, agglo_immediate, marker="o")
plt.title("Population de l'agglomeration immediate")
plt.xlabel("Annees")
plt.ylabel("Nombre d'habitants")
plt.xticks(annees)
plt.grid()
plt.savefig("agglo_immediate.png")


# ETAPE 18 : Graphique de l'agglomeration totale

plt.figure()
plt.plot(annees, agglo_totale, marker="o")
plt.title("Population de l'agglomeration totale")
plt.xlabel("Annees")
plt.ylabel("Nombre d'habitants")
plt.xticks(annees)
plt.grid()
plt.savefig("agglo_totale.png")


# ETAPE 19 : Graphique des 10 communes

plt.figure(figsize=(12, 7))

for row in top10:
    code = row[1]

    habitants = [
        dico2008[code],
        dico2016[code],
        dico2021[code],
        dico2023[code]
    ]

    plt.plot(
        annees,
        habitants,
        marker="o",
        label=dico_noms[code]
    )

plt.title("Evolution des 10 communes les plus peuplees")
plt.xlabel("Annees")
plt.ylabel("Nombre d'habitants")
plt.xticks(annees)
plt.legend()
plt.grid()
plt.tight_layout()
plt.savefig("top10.png")


# ETAPE 20 : Graphique de l'Yonne

plt.figure()
plt.plot(annees, yonne, marker="o")
plt.title("Population du departement de l'Yonne")
plt.xlabel("Annees")
plt.ylabel("Nombre d'habitants")
plt.xticks(annees)
plt.grid()
plt.savefig("yonne.png")


# ETAPE 21 : Graphique de comparaison

territoires = [
    "Auxerre",
    "Agglo immediate",
    "Agglo totale",
    "Yonne"
]

pourcentages = [
    evo_auxerre,
    evo_immediate,
    evo_totale,
    evo_yonne
]

plt.figure(figsize=(10, 5))
plt.bar(territoires, pourcentages)
plt.title("Evolution de la population de 2008 a 2023")
plt.ylabel("Evolution en pourcentage")
plt.grid(axis="y")
plt.tight_layout()
plt.savefig("comparaison.png")


# Affichage de tous les graphiques

plt.show()