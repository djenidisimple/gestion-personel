from nombre import*
profession = [ "Juri", "Prof", "Jardinier" ]
sexe_perso = [" M ", " M ", " M "]
presence = [1, 1, 1]
absence = [0, 0, 0]

# en affichage en realise une espace entre les valeurs de liste de type int cette fonction retourne une espace 
def espace_t(value, tab, i):
        es_prs=''
        c_4=0
        cal_prs = len(value)
        value_pre = tab[i] 
        # special pour la presence
        if value_pre <= 9 and value_pre >= 0:
                while c_4 < cal_prs -2:
                        es_prs += ' '
                        c_4+=1
        elif value_pre >= 10 and value_pre <= 99:
                while c_4 < cal_prs-3:
                        es_prs += ' '
                        c_4+=1
        elif value_pre >= 100:
                while c_4 < cal_prs-4:
                        es_prs += ' '
                        c_4+=1
        es_prs+='J'
        return es_prs

# en affichage en va realisez une espace avec les valeurs de type string
def espace_String(tab, i):
        es = ''
        c=0
        cal = len( tab[ long(tab) ] )  - len( tab[i] )
        
        if cal != 0 :
                while c <= cal+1 :
                        es += ' '
                        c+=1
        else:
                es += '  '
        return es
# en affichage en va realisez une espace avec le titre affichez en fonction avec les contenus du tableau
def espace_titre(tab, value):
        es = ''
        c=0
        cal = len( tab[ long(tab) ] )  - len( value )
        
        if cal > 0 :
                while c <= cal :
                        es += ' '
                        c+=1
        elif cal == 0:
                es += ' '
        elif cal < 0:
                es += ' '
        return es

# cette fonction cherche l'identifiant qui la valeur max
def long(tab):
        j=0
        k=1
        max = 0
        while j < len(tab):
                if len(tab[j]) > len(tab[k]):
                        k+=1
                        if k == len(tab)-1:
                           max = j
                           j = len(tab)     
                else:
                        j+=1
                        if j == len(tab)-1:
                                max = k
        return max    

# fonction qui affiche tous les personnels
def liste_personnel ():
        i=0
        es_nom=''
        es_prof=''
        es_sexe=''
        while i < len(nom_perso):
                rs = " | "+str( nom_perso[i] )+str( espace_String(nom_perso, i) )+" *|* "+str( profession[i] )+str( espace_String(profession, i) )+" *|* "+str( sexe_perso[i] )+str( espace_String(sexe_perso, i) )+" *|* "+str( presence[i] )+str( espace_t("presence",presence,i) )+" *|* "+str( absence[i] )+str( espace_t("absence",absence,i) )+' | '
                print( create_espace(20)+rs )
                i+=1
def centrer(j):
        c=0
        es = ''
        while c<= j//2:
                es += ' '
                c+=1
        return es   
def create_espace(value):
        j=0
        t=''
        while j<= value:
                t+=' '
                j+=1
        return t
def cadre_titre(long,value):
        j=0
        t='*'
        total = int(long)
        while j<= total+len(value)+2:
                t+='*'
                j+=1
        print(str(centrer(total))+t)
        print(str(centrer(total))+"*"+str(centrer(total))+str(value)+str(centrer(total))+"*")
        print(str(centrer(total))+t)
        
def cadre_menu(n,value):
        j=0
        i=0
        t='*'
        total = len(value)*10
        while j<= total:
                t+='*'
                j+=1
        print(str(create_espace(n))+t)
        while i <len(value):
                print(str(create_espace(n))+"*"+str( create_espace(5) )+str(i+1)+"."+str(value[i])+str( create_espace(11) )+str(create_espace(1))+str(espace_titre(value, value[i]))+"*")
                i+=1
        print(str(create_espace(n))+t)
# cette fonction affiche l'en tête de notre tableau
def titre(nom, profession_nom, sexe, presence, abs):
        l =''
        es_pres=''
        var_1 = nom
        var_2 = profession_nom           
        var_3 = sexe           
        var_4 = presence           
        var_5 = abs           
        j=0
        affiche = create_espace(21)+"|"+var_1+str( create_espace(1) )+str( espace_titre( nom_perso, var_1 ) )+" *|* "+var_2+str( espace_titre( profession, var_2 ) )+" *|* "+var_3+str( espace_titre( sexe_perso, var_3 ) )+" *|* "+var_4+es_pres+" *|* "+var_5+" | "
        # special ligne de la titre
        l='-'
        while j <= len(affiche) -22:
                l+='-'
                j+=1
        j=0
        c=0 
        var = '| Nombre total du personnel : '
        nb = str( nombre_personnes() )
        
        titre =  str(' Liste des personnels  ')
        es_g_titre = ''
        long_titre_centrer = len(titre)
        es_pour_fin =  j
        i=0
        while i <= es_pour_fin:
                es_g_titre += ' '
                i+=1
        print("\n")
        cadre_titre(40, "Liste des personnels")
        print('\n')
        print(create_espace(20)+l) 
        print(affiche)
        print(create_espace(20)+l)
        liste_personnel()
        print(create_espace(20)+l)
        print(create_espace(21)+f'{var}'+create_espace(27)+str( espace_titre( profession, var_2 ) )+str(nb)+' | ' )
        print(create_espace(20)+l)
        print('\n')