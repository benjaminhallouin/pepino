# pepino

Générateur automatique de Comptes Rendus d'Activité (CRA) en PDF avec gestion des jours fériés français.

## 🚀 Installation

```bash
# Cloner le repository
git clone https://github.com/votre-username/cra-generator.git
cd cra-generator

# Installer les dépendances
pip install -r requirements.txt
```

## 📖 Utilisation

### Utilisation basique

Générer un CRA sans jours d'absence :

```bash
python main.py --mois 10 --annee 2025
```

### Avec jours d'absence

```bash
python main.py --mois 11 --annee 2025 --absences 2025-11-05 2025-11-15 2025-11-20
```

### Version courte

```bash
python main.py -m 12 -a 2025 -abs 2025-12-10
```

### Personnalisation complète

```bash
python main.py \
  --mois 10 \
  --annee 2025 \
  --absences 2025-10-15 \
  --prestataire "Marie Curie" \
  --manager "Albert Einstein" \
  --output "Mon_CRA_Perso.pdf"
```

## 📋 Options disponibles

| Option          | Court  | Description                           | Requis | Défaut              |
|-----------------|--------|---------------------------------------|--------|---------------------|
| `--mois`        | `-m`   | Numéro du mois (1-12)                 | Oui    | -                   |
| `--annee`       | `-a`   | Année                                 | Oui    | -                   |
| `--absences`    | `-abs` | Liste de dates d'absence (YYYY-MM-DD) | Non    | []                  |
| `--prestataire` | -      | Nom du prestataire                    | Non    | Benjamin Hallouin   |
| `--manager`     | -      | Nom du manager                        | Non    | Jean-Baptiste Blond |
| `--output`      | `-o`   | Nom du fichier PDF de sortie          | Non    | Auto-généré         |
| `--version`     | -      | Affiche la version                    | Non    | -                   |
| `--help`        | `-h`   | Affiche l'aide                        | Non    | -                   |

## ✨ Fonctionnalités

- ✅ Génération de CRA au format PDF paysage A4
- ✅ Calendrier du lundi au dimanche
- ✅ Gestion automatique des jours fériés français (fixes + mobiles)
- ✅ Marquage automatique : 1 = présent, 0 = absent
- ✅ Cases grisées pour weekends et jours fériés
- ✅ Tableau récapitulatif des jours travaillés
- ✅ Sections de signature pour prestataire et manager
- ✅ Interface en ligne de commande intuitive

## 🇫🇷 Jours fériés gérés

### Jours fériés fixes

- 1er janvier (Jour de l'an)
- 1er mai (Fête du travail)
- 8 mai (Victoire 1945)
- 14 juillet (Fête nationale)
- 15 août (Assomption)
- 1er novembre (Toussaint)
- 11 novembre (Armistice 1918)
- 25 décembre (Noël)

### Jours fériés mobiles

- Lundi de Pâques
- Jeudi de l'Ascension
- Lundi de Pentecôte

## 📝 Exemple de sortie

Le fichier généré sera nommé : `LittleBIG October 2025 Timesheet.pdf`

Le PDF contient :

- Titre du mois et de l'année
- Calendrier mensuel avec marquage des jours
- Tableau récapitulatif (jours de prestations, astreintes, absences)
- Zones de signature pour le prestataire et le manager

## 🛠️ Utilisation en tant que module

```python
from main import generer_cra_pdf

# Générer un CRA
generer_cra_pdf(
    mois=10,
    annee=2025,
    jours_absences=['2025-10-15', '2025-10-20'],
    nom_prestataire="Benjamin Hallouin",
    nom_manager="Jean-Baptiste Blond"
)
```

## 📦 Dépendances

- Python 3.7+
- reportlab >= 4.0.0

## 🤝 Contribution

Les contributions sont les bienvenues ! N'hésitez pas à ouvrir une issue ou une pull request.

## 📄 Licence

MIT License - voir le fichier LICENSE pour plus de détails.

## 👤 Auteur

Benjamin Hallouin

---

**Note** : Ce projet génère des documents professionnels. Assurez-vous de vérifier les informations avant de soumettre votre
CRA.