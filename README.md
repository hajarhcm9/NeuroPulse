# ⌚ Smart Epilepsy Bracelet (NeuroPulse)

Prototype de bracelet connecté pour la détection anticipée des crises d'épilepsie. Projet d'équipe.

> **Prototype académique : ce n'est pas un dispositif médical.** Il ne doit pas servir à surveiller une personne.

## Contenu du dépôt

Ce dépôt contient uniquement la partie **IA** : un modèle TensorFlow/Keras et son script de prédiction.

```text
ml/
├── predictor.py              # chargement du modèle et prédiction
├── models/epilepsy_model.h5  # modèle entraîné
├── tests/                    # tests automatiques
└── requirements.txt
```

## Utilisation

```bash
cd ml
pip install -r requirements.txt
python predictor.py 40
python -m pytest
```

## Limites actuelles

- Le modèle reçoit **une seule valeur** en entrée.
- Sur les valeurs testées entre -1000 et 1000, sa probabilité reste sous le seuil d'alerte de 0,5 : aucune crise n'est signalée. Le format d'entrée et l'entraînement sont à vérifier.
- Le script d'entraînement et les données ne sont pas inclus.
