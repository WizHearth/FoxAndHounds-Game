# FOX AND HOUNDS


# GAMEBOARD : Initialisation du board

class gameBoard:
    def __init__(self, n):
        # Initialisation du nombre de lignes et colonnes :
        self.__n = n
        while (self.__n == 0) or (self.__n % 4 != 0):
            self.__n += 1

        # Création liste bi-dimensionnelle représentant le board :
        self.__board = []
        for i in range(self.__n):
            subList = []
            for j in range(self.__n):
                subList.append(0)
            self.__board.append(subList)
        
        # Placement Fox :
        self.__board[self.__n-1][self.__n//2] = -1

        # Placement Hounds :
        compteur = 1
        for i in range(1, self.__n, 2):
            self.__board[0][i] = compteur
            compteur += 1

    # Getters et setters :
    def get_n(self):
        return self.__n
    
    def get_board(self):
        return self.__board
 
    def get_case(self, i, j):
        return self.__board[i][j]
    def set_case(self, i, j, nouvelleValeur):
        self.__board[i][j] = nouvelleValeur
    
    
    # Methods :
    def afficherBoard(self):
        for i in range(self.__n):
            for j in range(self.__n):
                if self.__board[i][j] == 0:
                    print(".", end=" ")
                elif self.__board[i][j] == -1:
                    print("F", end=" ")
                else :
                    print(self.__board[i][j], end=" ")
            print("\n", end="")

class hound:
    def __init__(self, ligne, colonne):
        self.__ligne = ligne
        self.__colonne = colonne

    # Getters et setters :
    def get_ligne(self):
        return self.__ligne
    def get_colonne(self):
        return self.__colonne
    def set_ligne(self, nouvelleLigne):
        self.__ligne = nouvelleLigne
    def set_colonne(self, nouvelleColonne):
        self.__colonne = nouvelleColonne

    # Vérifie si le hound peut se déplacer vers une case précise
    def canMoveTo(self, board, ligne, colonne):
        if ligne < 0 or ligne >= board.get_n() or colonne < 0 or colonne >= board.get_n():
            return False
        if board.get_case(ligne, colonne) != 0:
            return False
        if (ligne == self.__ligne + 1) and (colonne == self.__colonne - 1 or colonne == self.__colonne + 1):
            return True
        return False

    def canMove(self, board):
        # Vérifie s’il existe un déplacement possible dans les 4 diagonales
        for dl in [-1, 1]:
            for dc in [-1, 1]:
                if self.canMoveTo(board, self.__ligne + dl, self.__colonne + dc):
                    return True
        return False

    # Déplace le hound après saisie 
    def move(self, board):
        for _ in range(100):
            ligne_str = input("Entrez ligne de destination : ")
            colonne_str = input("Entrez colonne de destination : ")

            if not (ligne_str.isdigit() and colonne_str.isdigit()):
                print("Entrer des nombres valides.")
                continue

            ligne = int(ligne_str) - 1
            colonne = int(colonne_str) - 1

            if self.canMoveTo(board, ligne, colonne):
                valeur_save = board.get_case(self.__ligne, self.__colonne)
                board.set_case(self.__ligne, self.__colonne, 0)
                self.__ligne = ligne
                self.__colonne = colonne
                board.set_case(ligne, colonne, valeur_save)
                print("Déplacement effectué !")
                break
            else:
                print("Déplacement impossible, réessayez.")


class fox(hound):
    def __init__(self, ligne, colonne):
        hound.__init__(self, ligne, colonne)

    def canMoveTo(self, board, ligne, colonne):
        if ligne < 0 or ligne >= board.get_n() or colonne < 0 or colonne >= board.get_n():
            return False
        if board.get_case(ligne, colonne) != 0:
            return False
        if (ligne == self.get_ligne() + 1 or ligne == self.get_ligne() - 1):
            if (colonne == self.get_colonne() + 1 or colonne == self.get_colonne() - 1):
                return True
        return False

    def win(self):
        return self.get_ligne() == 0
        
class foxAndHounds:
    def __init__(self):
        # Demande à l'utilisateur la taille du plateau
        n = int(input("Entrez la taille du plateau (minimum 4, multiple de 4 obligatoire) : "))

        # Création du plateau et des pions
        self.__board = gameBoard(n)
        taille = self.__board.get_n()
        self.__fox = fox(taille - 1, taille // 2)
        self.__hounds = [hound(0, j) for j in range(1, taille, 2)]

    def play(self):
        tour = 0
        fini = False

        while not fini:
            print("\n" + "=" * 20)
            print(f"   TOUR N°{tour + 1}")
            print("=" * 20)
            self.__board.afficherBoard()

            # Conditions de victoire Fox
            if self.__fox.win():
                print("\nFélicitations ! Le Fox a gagné !")
                fini = True
            # Conditions de victoire Hounds
            elif not self.__fox.canMove(self.__board):
                print("\nFélicitations ! Les Hounds ont gagné !")
                fini = True
            # Tour du Fox
            elif tour % 2 == 0:
                print("\nTour du Fox (F)")
                self.__fox.move(self.__board)
            # Tour des Hounds
            else:

                print(f"\nTour des Hounds (1 à {len(self.__hounds)})")

                for _ in range(100):
                    num_str = input(f"Choisissez un hound à déplacer (de 1 à {len(self.__hounds)}) : ")
                    if num_str.isdigit():
                        num_hound = int(num_str)
                        if 1 <= num_hound <= len(self.__hounds):
                            hound_choisi = self.__hounds[num_hound - 1]
                            if hound_choisi.canMove(self.__board):
                                hound_choisi.move(self.__board)
                                break
                            else:
                                print("Ce hound ne peut pas bouger, choisissez-en un autre.")
                        else:
                            print("Numéro invalide. Aucun déplacement effectué")
                    else:
                        print("Entrée invalide. Aucun déplacement effectué")

            tour += 1

# Lancement du jeu
partie = foxAndHounds()
partie.play()

