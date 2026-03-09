#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAX_FILMS 100 // Nombre maximum de films qu'un utilisateur peut avoir regardé
#define MAX_UTILISATEURS 100 // Nombre maximum d'utilisateurs

// Définition d'une structure représentant un film
typedef struct {
    char titre[50]; // Titre du film
} Film;

// Définition d'une structure représentant un utilisateur
typedef struct {
    int matricule; // Identifiant unique de l'utilisateur
    char nom[30]; // Nom de l'utilisateur
    char categorie[30]; // Catégorie de films préférée
    char acteurPref[30]; // Acteur préféré
    char realisateurPref[30]; // Réalisateur préféré
    Film filmsRegardes[MAX_FILMS]; // Tableau des films regardés
    int nbFilmsRegardes; // Nombre de films regardés
} Utilisateur;

// Fonction pour lire les utilisateurs depuis un fichier
void lireUtilisateurs(const char *nomfichier, Utilisateur *tabUser, int *nbUtilisateurs) {
    FILE *ptrFichier = fopen(nomfichier, "r");
    if (ptrFichier == NULL) {
        *nbUtilisateurs = 0;
        return;
    }

    *nbUtilisateurs = 0;
    while (fscanf(ptrFichier, "%d;%[^;];%[^;];%[^;];%[^;];%d\n",
                  &tabUser[*nbUtilisateurs].matricule,
                  tabUser[*nbUtilisateurs].nom,
                  tabUser[*nbUtilisateurs].categorie,
                  tabUser[*nbUtilisateurs].acteurPref,
                  tabUser[*nbUtilisateurs].realisateurPref,
                  &tabUser[*nbUtilisateurs].nbFilmsRegardes) == 6) {
        for (int i = 0; i < tabUser[*nbUtilisateurs].nbFilmsRegardes; i++) {
            fscanf(ptrFichier, "%[^\n]\n", tabUser[*nbUtilisateurs].filmsRegardes[i].titre);
        }
        (*nbUtilisateurs)++;
        if (*nbUtilisateurs >= MAX_UTILISATEURS) {
            printf("Attention : Limite des utilisateurs atteinte.\n");
            break;
        }
    }

    fclose(ptrFichier);
}


// Fonction pour créer un profil utilisateur
int creerProfil(const char *nomfichier, Utilisateur *tabUser, int *nbUtilisateurs) {
    Utilisateur newUser; // Nouvel utilisateur

    newUser.matricule = *nbUtilisateurs + 1; // Génère un matricule unique pour le nouvel utilisateur

    // Récupération des informations de l'utilisateur via des saisies clavier
    FILE *file = fopen("utilisateurs_py.txt", "r");
    if (file == NULL) {
        printf("Erreur d'ouverture du fichier utilisateurs_py.txt.\n");
        return -1;
    }

    fscanf(file, "%[^;];", newUser.nom);
    fscanf(file, "%[^;];", newUser.realisateurPref);
    fscanf(file, "%[^;];", newUser.acteurPref);
    fscanf(file, "%[^;];", newUser.categorie);

    fclose(file);
   newUser.nbFilmsRegardes = 0; // Initialise le nombre de films regardés à 0

    tabUser[*nbUtilisateurs] = newUser; // Ajoute le nouvel utilisateur au tableau
    (*nbUtilisateurs)++; // Incrémente le nombre d'utilisateurs

    ecrireProfil(nomfichier, &newUser); // Sauvegarde le profil dans le fichier

    printf("Profil créé avec succès ! Votre matricule est %d\n", newUser.matricule);
    return newUser.matricule;
}

// Fonction pour sauvegarder un profil utilisateur dans le fichier
void ecrireProfil(const char *nomfichier, Utilisateur *utilisateur) {
    FILE *ptrFichier = fopen(nomfichier, "a"); // Ouvre le fichier en mode ajout
    if (ptrFichier == NULL) { // Vérifie si l'ouverture a échoué
        printf("Erreur d'ouverture du fichier.\n");
        return;
    }

    // Écrit les informations de l'utilisateur dans le fichier
    fprintf(ptrFichier, "\n%d;%s;%s;%s;%s;%d",
            utilisateur->matricule,
            utilisateur->nom,
            utilisateur->categorie,
            utilisateur->acteurPref,
            utilisateur->realisateurPref,
            utilisateur->nbFilmsRegardes);
    fclose(ptrFichier); // Ferme le fichier
}

// Fonction principale
int main() {
    const char *nomfichier = "Utilisateurs.txt"; // Nom du fichier des utilisateurs

    Utilisateur utilisateurs[100]; // Tableau des utilisateurs
    int nbUtilisateurs; // Nombre total d'utilisateurs

    lireUtilisateurs(nomfichier, utilisateurs, &nbUtilisateurs); // Charge les utilisateurs depuis le fichier

    int matricule = creerProfil(nomfichier, utilisateurs, &nbUtilisateurs); // Création d'un nouveau profil
    
    FILE *fileMatricule = fopen("matricule.txt", "w");  
    if (fileMatricule == NULL) {
        printf("Erreur d'ouverture du fichier matricule.txt.\n");
        return 1;
    }
    fprintf(fileMatricule, "%d", matricule);
    fclose(fileMatricule);

    printf("Au revoir !\n");

    return 0; // Fin du programme
}
