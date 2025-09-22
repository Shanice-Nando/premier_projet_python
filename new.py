unites = {
    0: "zéro", 1: "un", 2: "deux", 3: "trois", 4: "quatre",
    5: "cinq", 6: "six", 7: "sept", 8: "huit", 9: "neuf"
}

dizaines = {
    10: "dix", 11: "onze", 12: "douze", 13: "treize", 14: "quatorze",
    15: "quinze", 16: "seize", 20: "vingt", 30: "trente", 40: "quarante",
    50: "cinquante", 60: "soixante", 80: "quatre-vingt"
}

def nombre_en_lettres(n):
    if n < 10:
        return unites[n]
    elif n < 20:
        return dizaines.get(n, "dix-" + unites[n-10])
    elif n < 70:
        dizaine, unite = divmod(n, 10)
        texte = dizaines[dizaine*10]
        if unite == 1:
            texte += "-et-un"
        elif unite > 0:
            texte += "-" + unites[unite]
        return texte
    elif n < 80:
        # 70 à 79 
        return "soixante-" + nombre_en_lettres(n-60)
    elif n < 100:
        # 80 à 99
        texte = "quatre-vingt"
        if n == 80:
            return texte + "s"
        else:
            return texte + "-" + nombre_en_lettres(n-80)
    elif n < 1000:
        centaine, reste = divmod(n, 100)
        if centaine == 1:
            texte = "cent"
        else:
            texte = unites[centaine] + " cent"
            if reste == 0:
                texte += "s" 
        if reste > 0:
            texte += " " + nombre_en_lettres(reste)
        return texte
    elif n < 10000:
        millier, reste = divmod(n, 1000)
        if millier == 1:
            texte = "mille"
        else:
            texte = unites[millier] + " mille"
        if reste > 0:
            texte += " " + nombre_en_lettres(reste)
        return texte


nombre = int(input("Entrez un nombre (0-9999) : "))
if 0 <= nombre <= 9999:
    print(f"{nombre} en lettres est : {nombre_en_lettres(nombre)}")
else:
    print("Veuillez entrer un nombre entre 0 et 9999.")