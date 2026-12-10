from typing import List, Union, Dict

from Configuration import (
    NOM_DU_CRENEAU_UNIQUE,
    NOM_DU_CRENEAU_POUR_MAIL,
    PLACES_PRISES,
    CAPACITE,
    PLACES_LIBRES,
    DESCRIPTION,
    PRECISIONS
)


class CreneauAtelier:

    def __init__(self, nom_du_creneau_unique: str, nom_pour_le_mail: str, description: str, precisions: str, capacite: int):
        
        #Il faut que nom_du_creneau_unique ne soit pas utilisé pour un autre atelier car il sert d'identifiant!
        self.__nom_du_creneau_unique = nom_du_creneau_unique
        self.__nom_du_creneau_pour_mail = nom_du_creneau_pour_mail
        self.__description = description
        self.__precisions = precisions
        self.__capacite = capacite
        self.__places_prises = 0

        return

    def __eq__(self, autre_atelier):
        if autre_atelier is None:
            return False
        return self.__nom_du_creneau_unique == autre_atelier.__nom_du_creneau_unique

    def __str__(self):
        return self.__nom_du_creneau_unique

    def __hash__(self):
        return hash(str(self))

    @property
    def nom_du_creneau_unique(self) -> str:
        return self.__nom_du_creneau_unique

    @property
    def nom_du_creneau_pour_mail(self) -> str:
        return self.__nom_du_creneau_pour_mail

    @property
    def description(self) -> str:
        return self.__description

    @property
    def precisions(self) -> str:
        return self.__precisions

    @property
    def capacite(self) -> int:
        return self.__capacite

    @property
    def places_prises(self) -> int:
        return self.__places_prises

    @places_prises.setter
    def places_prises(self, places_prises: int):
        # Permet de vérifier que la valeur que l'on cherche à attribuer à places_prises est logique, avant de la lui attribuer

        if places_prises < 0:
            raise Exception(
                f"Le nombre de places prises ({places_prises}) ne peut pas être négatif"
            )

        if places_prises > self.capacite:
            raise Exception(
                f"Le nombre de place prises ({places_prises}) ne peut pas être plus grand que la capacité de l'atelier"
                f"({self.capacite})"
            )

        self.__places_prises = places_prises

    @property
    def l_atelier_est_plein(self) -> bool:
        return self.__places_prises >= self.capacite

    @property
    def toutes_les_infos(self) -> Dict[str, Union[str, int]]:
        #Crée un dictionnaire avec toutes les infos utiles de l'atelier

        return {
            NOM_DU_CRENEAU_UNIQUE: self.nom_du_creneau_unique,
            NOM_DU_CRENEAU_POUR_MAIL: self.nom_du_creneau_pour_mail,
            DESCRIPTION: self.description,
            PRECISIONS: self.precisions,
            CAPACITE: self.capacite,
            PLACES_PRISES: self.places_prises,
            PLACES_LIBRES: self.capacite - self.places_prises
        }


def get_workshop_from_name(liste_ateliers: List[CreneauAtelier], nom_du_creneau_unique: str) -> CreneauAtelier | None:
    #Cherche un atelier à partir de son nom dans une liste d'ateliers

    itr = iter(liste_ateliers)

    while (atelier := next(itr, None)) is not None:
        if atelier.nom_du_creneau_unique == nom_du_creneau_unique:
            return atelier

    return None
