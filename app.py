def repertoire(K):
    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    K = K.upper()
    mot_unique = ""
    for c in K:
        if c not in mot_unique and c in alphabet:
            mot_unique += c

    #on construit maintenant l'alphabet chiffré
    alphabetC = mot_unique
    for c in alphabet:
        if c not in alphabetC:
            alphabetC += c

    return alphabet, alphabetC

def E(M, K):
    alphabet, alphabetC = repertoire(K)
    M = M.upper()
    C = ""
    for c in M:
        if c in alphabet:
            i = alphabet.index(c)
            C += alphabetC[i]
        else:
            C += c
    return C

def D(C, K):
    alphabet, alphabetC=repertoire(K)
    C=C.upper()
    M=""
    for c in C:
        if c in alphabetC:
            i=alphabetC.index(c)
            M +=alphabet[i]
        else:
            M += c

    return M

while True:
    
    print("=== CHIFFREMENT PAR REPERTOIRE ===\n")
    print("1 - Chiffrer un message (E)")
    print("2 - Déchiffrer un message (D)")
    print("3 - Quiter")
    choix= input("\n Votre choix est 1, 2 ou 3: ")

    if choix == "1":
        K= input("Entrez la clé de chiffrement: ")
        M= input("Entrez le message à chiffré: ")
        C=E(M,K)
        print("\n--- RESULTAT ---")
        print("Clé (K): ", K.upper())
        print("Message clair (M): ", M.upper())
        print("Messge chiffré (C): ", C)

    elif choix == "2":
        C= input("Entrez le message chiffré: ")
        K= input("Entrez la clé de chiffrement: ")
        M= D(C,K)
        print("\n--- RESULTAT ---")
        print("Message chiffé (C): ", C.upper())
        print("Message déchiffré (M): ", M)
    elif choix == "3":
        print("\n Fin du programme")
        break

    else:
        print("\n Choix invalide, choisissez 1, 2 ou 3")
