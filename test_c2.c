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


// Fonction pour sauvegarder un profil utilisateur dans le fichier
void ecrireProfil(const char *nomfichier, Utilisateur *utilisateur) {
    FILE *ptrFichier = fopen(nomfichier, "a"); // Ouvre le fichier en mode ajout
    if (ptrFichier == NULL) { // Vérifie si l'ouverture a échoué
        printf("Erreur d'ouverture du fichier.\n");
        return;
    }

    // Écrit les informations de l'utilisateur dans le fichier
    fprintf(ptrFichier, "%d;%s;%s;%s;%s;%d\n",
            utilisateur->matricule,
            utilisateur->nom,
            utilisateur->categorie,
            utilisateur->acteurPref,
            utilisateur->realisateurPref,
            utilisateur->nbFilmsRegardes);
    fclose(ptrFichier); // Ferme le fichier
}

// Fonction pour trouver un utilisateur par son matricule
int trouverUtilisateur(Utilisateur *tabUsers, int nbUtilisateurs, int matricule) {
    for (int i = 0; i < nbUtilisateurs; i++) {
        if (tabUsers[i].matricule == matricule) { // Si le matricule correspond
            return i; // Retourne l'indice de l'utilisateur
        }
    }
    return -1; // Retourne -1 si aucun utilisateur n'est trouvé
}

// Fonction pour ajouter un film regardé par un utilisateur
void regarderFilm(const char *nomfichier, Utilisateur *tabUsers, int matricule, char *film, int nbUtilisateurs) {
    int indexUtilisateur = trouverUtilisateur(tabUsers, nbUtilisateurs, matricule); // Cherche l'utilisateur par son matricule
    if (indexUtilisateur == -1) { // Si l'utilisateur n'est pas trouvé
        printf("Matricule non trouvé !\n");
        return;
    }

    Utilisateur *utilisateur = &tabUsers[indexUtilisateur]; // Référence à l'utilisateur

    if (utilisateur->nbFilmsRegardes >= MAX_FILMS) { // Vérifie si la limite des films est atteinte
        printf("Limite de films regardés atteinte !\n");
        return;
    }

    // Ajoute le film à la liste des films regardés de l'utilisateur
    utilisateur->nbFilmsRegardes++;
    strcpy(utilisateur->filmsRegardes[utilisateur->nbFilmsRegardes - 1].titre, film);

    // Sauvegarde les modifications dans le fichier
    sauvegarderUtilisateurs(nomfichier, tabUsers, nbUtilisateurs);

    //sauvegarderUtilisateurs(nomfichier, tabUsers, nbUtilisateurs); // Sauvegarde les modifications dans le fichier
    printf("Film ajouté avec succès au profil utilisateur %d.\n", matricule);
}

// Fonction pour calculer la similarité de Jaccard entre deux utilisateurs
float similariteJaccard(Utilisateur *u1, Utilisateur *u2) {
    int intersection = 0; // Nombre de films en commun
    int unionCount = u1->nbFilmsRegardes + u2->nbFilmsRegardes; // Total des films des deux utilisateurs

    // Compare les films des deux utilisateurs
    for (int i = 0; i < u1->nbFilmsRegardes; i++) {
        for (int j = 0; j < u2->nbFilmsRegardes; j++) {
            if (strcmp(u1->filmsRegardes[i].titre, u2->filmsRegardes[j].titre) == 0) {
                intersection++;
                unionCount--; // Évite les doublons dans l'union
            }
        }
    }

    if (unionCount == 0) return 0.0; // Évite la division par zéro
    return (float)intersection / unionCount; // Retourne la similarité
}

// Fonction pour recommander des films à un utilisateur
void recommanderFilms(Utilisateur *utilisateurs, int nbUtilisateurs, Utilisateur *cible) {
    float maxSimilarite = 0.0;
    Utilisateur *meilleurMatch = NULL;

    // Parcourt tous les utilisateurs pour trouver le plus similaire
    for (int i = 1; i < nbUtilisateurs; i++) {
        if (utilisateurs[i].matricule != cible->matricule) { // Ignore l'utilisateur cible lui-même
            float similarite = similariteJaccard(&utilisateurs[i], cible); // Calcule la similarité
            if (similarite > maxSimilarite) { // Met à jour le meilleur match si nécessaire
                maxSimilarite = similarite;
                meilleurMatch = &utilisateurs[i];
            }
        }
    }

    if (meilleurMatch != NULL) { // Si un utilisateur similaire est trouvé
        printf("Recommandations de films pour %s:\n", cible->nom);
        for (int i = 0; i < meilleurMatch->nbFilmsRegardes; i++) {
            int dejaVu = 0;
            for (int j = 0; j < cible->nbFilmsRegardes; j++) {
                if (strcmp(meilleurMatch->filmsRegardes[i].titre, cible->filmsRegardes[j].titre) == 0) {
                    dejaVu = 1; // Vérifie si le film est déjà vu
                    break;
                }
            }
            if (!dejaVu) { // Si le film n'est pas déjà vu, il est recommandé
                printf("- %s\n", meilleurMatch->filmsRegardes[i].titre);
                FILE *fileRecommandations = fopen("recommendations.txt", "a");
                if (fileRecommandations != NULL) {
                    freopen("recommendations.txt", "w", fileRecommandations); // Efface le contenu du fichier
                    fprintf(fileRecommandations, "%s\n", meilleurMatch->filmsRegardes[i].titre);
                    fclose(fileRecommandations);
                    printf("- %s\n", meilleurMatch->filmsRegardes[i].titre); // Affiche la recommandation
                } else {
                    printf("Erreur d'ouverture du fichier recommendations.txt.\n");
                }
            }
        }
    } else {
        printf("Aucune recommandation disponible.\n");
    }
}

// Fonction pour sauvegarder tous les utilisateurs dans un fichier
void sauvegarderUtilisateurs(const char *nomfichier, Utilisateur *utilisateurs, int nbUtilisateurs) {
    FILE *ptrFichier = fopen(nomfichier, "w"); // Ouvre le fichier en mode écriture
    if (ptrFichier == NULL) { // Vérifie si l'ouverture a échoué
        perror("Erreur lors de l'ouverture du fichier");
        return;
    }

    // Parcourt tous les utilisateurs et sauvegarde leurs données
    for (int i = 0; i < nbUtilisateurs; i++) {
        fprintf(ptrFichier, "%d;%s;%s;%s;%s;%d\n",
            utilisateurs[i].matricule,
            utilisateurs[i].nom,
            utilisateurs[i].categorie,
            utilisateurs[i].acteurPref,
            utilisateurs[i].realisateurPref,
            utilisateurs[i].nbFilmsRegardes);

        for (int j = 0; j < utilisateurs[i].nbFilmsRegardes; j++) {
            fprintf(ptrFichier, "%s\n", utilisateurs[i].filmsRegardes[j].titre);
        }
    }


    fclose(ptrFichier); // Ferme le fichier
    printf("Données sauvegardées avec succès dans le fichier %s.\n", nomfichier);
}



// Fonction principale
int main() {
    const char *nomfichier = "Utilisateurs.txt"; // Nom du fichier des utilisateurs
    int choix; // Variable pour stocker le choix du menu

    Utilisateur utilisateurs[100]; // Tableau des utilisateurs
    int nbUtilisateurs; // Nombre total d'utilisateurs

    int matricule;
    FILE *fileMatricule = fopen("matricule.txt", "r");
    if (fileMatricule == NULL) {
        printf("Erreur d'ouverture du fichier matricule.txt.\n");
        return 1;
    }
    fscanf(fileMatricule, "%d", &matricule);
    fclose(fileMatricule);


    lireUtilisateurs(nomfichier, utilisateurs, &nbUtilisateurs); // Lecture des utilisateurs depuis le fichier

    char film[50];
    FILE *fileFilms = fopen("film_vu.txt", "r");
    if (fileFilms == NULL) {
        printf("Erreur d'ouverture du fichier film_vu.txt.\n");
        return 1;
    }

    fscanf(fileFilms, "%[^\n]\n", film);
    fclose(fileFilms);
    regarderFilm(nomfichier, utilisateurs, matricule, film, nbUtilisateurs); // Ajout du film regardé



    int indexUtilisateur = trouverUtilisateur(utilisateurs, nbUtilisateurs, matricule); // Trouve l'utilisateur
    if (indexUtilisateur == -1) {
        printf("Matricule non trouvé !\n");
    } else {
        recommanderFilms(utilisateurs, nbUtilisateurs, &utilisateurs[indexUtilisateur]); // Recommande des films
    }


    //(nomfichier, utilisateurs, nbUtilisateurs); // Sauvegarde les données avant de quitter
    printf("Au revoir !\n");

    return 0; // Fin du programme
}
