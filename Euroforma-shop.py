def euroforma_shop():
    print("Bienvenue chez EuroformaShop !")
    
    # Demande du nombre d'articles
    nb_articles = int(input("Entrez le nombre d'articles dans votre chariot : "))
    
    # Initialisation du tableau des prix
    prix_articles = []
    total = 0
    
    # Saisie des prix des articles
    for i in range(nb_articles):
        prix = float(input(f"Entrez le prix de l'article {i+1} : "))
        prix_articles.append(prix)
        total += prix
        print(f"Total actuel : {total:.2f} €")
    
    print(f"Le montant total à payer est de {total:.2f} €")
    
    # Paiement
    montant_insere = 0
    while montant_insere < total:
        montant_insere = float(input("Insérez le montant en espèces : "))
        
        if montant_insere < total:
            print(f"Il manque {total - montant_insere:.2f} €")
    
    # Calcul et rendu de monnaie
    monnaie = montant_insere - total
    if monnaie > 0:
        print(f"Voici votre monnaie : {monnaie:.2f} €")
    
    # Message de fin
    print("Merci bien.")
    print("À très bientôt dans notre magasin EuroformaShop !")

# Exécution du programme
euroforma_shop()

