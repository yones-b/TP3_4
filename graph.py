def ajouter_noeud(d,n):

    if n not in d:

        d[n] = []


def ajouter_arete(d,n,a):

    try:
        if a not in d[n]:
            d[n].append(a)

    except:
        print("Il y a une erreur")


def parcours_en_profondeur(g,deb):

    a_explorer = [deb]
    deja_visites = []

    while (len(a_explorer) != 0):

        n = a_explorer[len(a_explorer)-1]
        a_explorer.pop()

        if n not in deja_visites:
            print("premiere visite de ",n)
            deja_visites.append(n)

        for a in g[n]:
            if a not in deja_visites:
                a_explorer.append(a)
