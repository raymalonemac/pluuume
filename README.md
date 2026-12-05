# ✨ La Magie de Pluuume ✨

Un jeu de Noël en français pour les enfants de 7 ans qui apprennent à lire et à compter, pensé pour les enfants **dyslexiques**.

Pluuume, un paresseux magique (prononcé « Pluuuuume ! »), guide l'enfant, l'appelle par son prénom et l'encourage. Abby, la golden retriever, passe dire bonjour de temps en temps. 🐶

**▶️ Jouer :** https://raymalonemac.github.io/pluuume/

## Les jeux

| Jeu | Ce qu'on apprend | Niveaux |
|---|---|---|
| 🎁 Compte les trésors | Compter jusqu'à 15 (on peut toucher les objets pour les compter) | 3 |
| 🧮 Calcul magique | Additions et soustractions avec des images | 4 |
| 🔤 Lettres jumelles | Distinguer b / d / p / q / m / n | 3 |
| 🧩 Syllabes de Noël | Remettre les syllabes d'un mot dans l'ordre | 2 |
| ✏️ Mots magiques | Trouver la lettre manquante, puis écrire le mot | 3 |

## Pensé pour la dyslexie

- Polices lisibles (Lexend, Andika ou Comic), espacement des lettres plus large, texte sur fond crème
- Toutes les consignes sont **lues à voix haute** (voix française, en fr-CA si disponible), avec un bouton 🔊 pour réécouter, et une option de voix lente
- Syllabes colorées en alternance (bleu / rouge)
- Petites phrases pour retenir les lettres : « b comme bonbon », « d comme dinde »…
- Pas de chronomètre ni de pénalité : après deux essais, la bonne réponse brille
- La difficulté s'adapte toute seule (on monte de niveau à 4/5, on redescend à 1/5)

## Progression

Chaque partie gagnée ajoute une boule au **sapin magique**. Après 24 boules, l'étoile s'allume. Les étoiles, le niveau et le taux de réussite de chaque jeu sont enregistrés par prénom dans le navigateur (`localStorage`). Plusieurs enfants peuvent jouer sur le même appareil.

## Technique

Un seul fichier `index.html`, sans dépendances ni étape de build. Sons et musique générés avec la Web Audio API, voix par la Web Speech API.

---
Designed by Ray Malone
