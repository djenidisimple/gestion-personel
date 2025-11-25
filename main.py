from listepersonnel import *
menus = [ '  Ajouter des personnels ' ,'  Demande d\'absence! ', '  Supprimer des personnels ', '  Modifier des personnels ', '  Quittez  ' ]
mini_menu = [ '  Nom ' , '  Profession ', '  Sexe ' ]
numero_menu = ['1','2','3','4','5']

tab_sexe = ['M', 'F']
        
 #Mickael::<< Fonction sur l'ajout de personnels
def Ajout_de_personnel(nom,profesion,sexe):
    # Pour Ajouter le nom du personnel
    nom_perso.append(nom)
    # Pour Ajouter le proffesion du personnel
    profession.append(profesion)
    # Pour Ajouter le sexe du personnel
    sexe_perso.append(sexe)
    # Pour la presence
    presence.append(1)
    # Pour l'absence
    absence.append(0)
print("\n")

# Brunel::<< Suppression de personnel
def  Suppression(nom) :
    if nom in nom_perso :
        id = nom_perso.index(nom)
        resultat = "Le personnel qui a le Nom : "+nom+" et la Profession: "+profession[id]+" a été supprimer\n"
        # suppression
        nom_perso.pop(id)
        profession.pop(id)
        sexe_perso.pop(id) 
        presence.pop(id)
        absence.pop(id)
    else :
        # gestion d'erreur
        resultat = create_espace(20)+"La personne n'est pas dans la liste du personnel\n"
    print(resultat)
        
#Romuald::<<Modification 
def modifier_nom(i,nom_nouv):
    nom_perso[i] = nom_nouv

def modifier_profession(i, profession_nouv):
    profession[i] = profession_nouv

def modifier_sexe(i, sexe_nouv):
    sexe_perso[i] = " "+sexe_nouv+" "

def existChiffre(value):
    i=0
    compte=0
    chiffre = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    while compte < 1:
        if value[i] in chiffre:
            compte=1
        elif i == len(value)-1:
            compte = 2
        i+=1
    return compte == 1

def ajouter_nom_and_prof(value):
    v_1 = input(create_espace(20)+"Entrer {} à ajouter : ".format(value))
    while v_1 in nom_perso or existChiffre(v_1):
            if v_1 in nom_perso:
                print( create_espace(20)+"{} existe déjà! Veuilez insérer un autre!".format(value) )
            elif existChiffre(v_1):
                print( create_espace(20)+"Veuilez insérer {} sans un chiffre!".format(value) )
            v_1 = input( create_espace(20)+"Entrer {} à ajouter : ".format(value) )
            print('\n')
    return v_1
def ajout_sexe(value):
    print( create_espace(20)+"M: Masculin et F: Féminin" )
    v = input( create_espace(20)+"Entrer {} à ajouter : ".format(value) )
    
    while v not in tab_sexe:
            print( create_espace(20)+"Veuilez insérer une valeur soit F ou M!" )
            v = input( create_espace(20)+"Entrer {} à ajouter : ".format(value) )
            print('\n')
    return v
    

def gestion_ajouter():
    response = ['','','']
    # ajout de nom
    response[0] = ajouter_nom_and_prof('le nom')
    # ajouter la profession
    response[1] = ajouter_nom_and_prof('la profession')
    # ajouter le sexe
    response[2] = ajout_sexe('le sexe')
    Ajout_de_personnel(response[0], response[1] , " "+str(response[2])+" ")
    response = []

def modification(value):
    print('\n')
    print(create_espace(20)+"Modification de "+str(value))
    print('\n')
    v_2 = input(create_espace(20)+"Entrer le nom du personnel correspondant au {} a modifier : ".format(value))
    while v_2 not in nom_perso:
        print(create_espace(20)+"Ce nom n'existe pas! Veulliez verifier le nom qui existe dans le tableau en haut!")
        v_2 = input(create_espace(20)+"Entrer le nom du personnel correspondant au {} a modifier : ".format(value))
        print('\n')
    index_x = nom_perso.index(v_2) 
    return index_x

def gestion_suppression():
    v_1 = input(create_espace(20)+"Entrer le nom à supprimer :  ")
    Suppression(v_1)

def gestion_modif():
    i=1
    for x in mini_menu:
        print( create_espace(20)+str(i)+" . "+str(x) )
        i+=1
    print('\n')
    v_1 = input(create_espace(20)+"Entrer le donnée à modifier :  ")
    v_3 = ''
    if v_1 == '1':
        
        index_nom = modification('nom')
        v_2 = input(create_espace(20)+"Entrer le nouveaux nom : ")
        modifier_nom(index_nom, v_2)
        print(create_espace(20)+"Modification reussie!")
        
    elif v_1 == '2':
        
        index_prof = modification('profession')
        v_2 = input(create_espace(20)+"Entrer le nouveaux profession : ")
        modifier_profession(index_prof,v_2)
        print(create_espace(20)+"Modification reussie!")
        
    elif v_1 == '3':
        
        index_sexe = modification('Sexe') 
        v_2 = input(create_espace(20)+"Entrer le nouveaux sexe : ")
        modifier_sexe(index_sexe,v_2)
        print(create_espace(20)+"Modification reussie!")
    else:
        numero_option = ['1', '2', '3']
        while v_1 not in numero_option:
            print(create_espace(20)+"cette commande n'existe pas! veuillez saisir des nombres qui existe dans la liste en haut")
            gestion_modif() 

# Julio::<< Demande d'absence
def demand_Abs():
        tab_number = []
        i=0
        t = False
        while i < 10:
            tab_number.append(f"{i}")
            i+=1
        print(create_espace(20)+"Demander une absence\n")
        v = input(create_espace(20)+"Entrer le nom du personnel : ")
        while v not in nom_perso:
            print("\nErreur ce nom n'existe pas!\n")
            v = input(create_espace(20)+"Entrer le nom du personnel : ")
        j = nom_perso.index(v)
        v = input(create_espace(20)+"Entrer la durée d'absence : ")
        if len(v) == 2:
            if v[0] in tab_number and v[1] in tab_number:
                t = True
        elif len(v) == 1:
            if v in tab_number:
                t = True
        else:
            print(create_espace(20)+"Veulliez entrer un nombre comportent deux chiffres seulement!")
        while t == False:
            v = input(create_espace(20)+"Entrer la durée d'absence : ")
        absence[j] += int(v)

def deux_affiche(value):
    v_2 = input(create_espace(20)+"Voulez-vous allez au menu principale (O ou N)? : ")
    if v_2 == "O":
        titre(" Nom", "Profession", "Sexe", "Présence", "Absence")
        cadre_titre(40, "Gestion de personnel")
        cadre_menu(26,menus)
        print('\n')
        affichage_range_n()
        print('\n')
    elif v_2 == "N":
        if  value == '1':
            gestion_ajouter()
        elif value == '2':
            demand_Abs()
        elif value == '3':
            gestion_suppression()
        elif value == '4':
            gestion_modif()
        deux_affiche(value)
    else:
        print(create_espace(20)+"Cette commande n'existe pas!")
        while v_2!= 'O' or v_2!='N':
            deux_affiche(value)

def affichage_range_n():
    v = input(create_espace(20)+" Entrer le numéro correspondant à votre tâche :  ")
    print('\n')
    if v == '1' :
        # on ajouter des sonnées ici
        gestion_ajouter()
        titre(" Nom", "Profession", "Sexe", "Présence", "Absence")
        deux_affiche('1')
    elif v == '2':
        # demande d'absence
        demand_Abs()
        titre(" Nom", "Profession", "Sexe", "Présence", "Absence")
        deux_affiche('2')
    elif v == '3':
        # suppression des données ici
        gestion_suppression()
        titre(" Nom", "Profession", "Sexe", "Présence", "Absence")
        deux_affiche('3')
    elif v=='4':
        # modification des données ici
        gestion_modif()
        titre(" Nom", "Profession", "Sexe", "Présence", "Absence")
        deux_affiche('4')
    elif v == '5':
        # terminer en quitte l'application ici
        print(create_espace(20)+'Merci! d\'avoir utiliser notre logiciel à la prochaine!')
        print('\n')
    else:
        print(create_espace(20)+"Cette commande n'existe pas! Veuilliez saisir un nombre!")
        while v not in numero_menu:
                print('\n')
                v = input(create_espace(20)+" Entrer le numéro correspondant à votre tâche :  ")
                print('\n')

titre(" Nom", "Profession", "Sexe", "Présence", "Absence")
cadre_titre(40, "Gestion de personnel")
print('\n')
cadre_menu(26,menus)
print("\n")  
affichage_range_n()