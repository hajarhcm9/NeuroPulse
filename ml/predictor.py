"""Prédiction d'une crise d'épilepsie à partir d'une valeur de signal."""
import argparse
from pathlib import Path

import numpy as np
from tensorflow.keras.models import load_model

MODEL_PATH = Path(__file__).resolve().parent / "models" / "epilepsy_model.h5"
SEUIL = 0.5


class EpilepsyPredictor:
    def __init__(self, model_path=MODEL_PATH):
        model_path = Path(model_path)
        if not model_path.exists():
            raise FileNotFoundError(f"Modèle introuvable : {model_path}")
        # compile=False : le modèle sert uniquement à prédire
        self.model = load_model(model_path, compile=False)

    def predict(self, signal_value):
        """Retourne la probabilité de crise pour une valeur de signal."""
        try:
            data = np.array([[float(signal_value)]])
            probability = float(self.model.predict(data, verbose=0)[0][0])
        except (TypeError, ValueError) as erreur:
            return {"error": str(erreur)}

        is_seizure = probability > SEUIL
        return {
            "probability": round(probability, 4),
            "is_seizure": is_seizure,
            "status": "🚨 CRISE DETECTEE" if is_seizure else "✅ NORMAL",
        }


def main():
    parser = argparse.ArgumentParser(description="Teste le modèle sur une valeur.")
    parser.add_argument("valeur", type=float, help="valeur brute du signal")
    print(EpilepsyPredictor().predict(parser.parse_args().valeur))


if __name__ == "__main__":
    main()
