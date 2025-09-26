import utils
from graph import ajouter_arete,ajouter_noeud,parcours_en_profondeur


d = {'A':['B'],
     'B':[],
     'C':['A','B'],
     'D':['C'],
     'E':['D','C']
     
     
     
     }

ajouter_noeud(d,'F')
ajouter_arete(d,'F','E')
ajouter_arete(d,'X','E')
utils.display_graph_from_dict(d)


parcours_en_profondeur(d,'F')