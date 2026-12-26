"""Démo locale d'un générateur conditionnel déjà entraîné, sans accès aux données."""
import argparse
from pathlib import Path

import numpy as np

from .data import CLASSES
from .evaluation import generate_conditioned

MAX_IMAGES = 8
DISCLAIMER = (
    "Images synthétiques pour un projet pédagogique. La classe choisie est une "
    "condition de génération, pas un diagnostic ni une validation médicale."
)


def load_generator(path):
    """Charger uniquement un fichier Keras local et de confiance."""
    from tensorflow import keras
    from .generative import LATENT_DIM

    path = Path(path)
    if path.suffix != ".keras" or not path.is_file():
        raise ValueError("Indiquez un décodeur/générateur .keras local existant.")
    model = keras.models.load_model(path, compile=False, safe_mode=True)
    shapes = [tuple(x.shape[1:]) for x in model.inputs]
    if shapes != [(LATENT_DIM,), (len(CLASSES),)] or tuple(model.output_shape[1:]) != (64, 64, 3):
        raise ValueError("Le checkpoint doit être un décodeur CVAE ou générateur cGAN conditionnel.")
    return model


def load_generator_weights(path, model_type):
    """Restore the saved notebook decoder weights without fitting anything."""
    from .generative import build_decoder

    path = Path(path)
    if not path.name.endswith(".weights.h5") or not path.is_file():
        raise ValueError("Indiquez un fichier .weights.h5 local existant et de confiance.")
    names = {"cvae": "decodeur_cvae", "cgan": "generateur_cgan"}
    if model_type not in names:
        raise ValueError("Choisir cvae ou cgan pour les poids du notebook.")
    model = build_decoder(conditional=True, name=names[model_type])
    model.load_weights(path)  # Strict topology matching; no skip_mismatch.
    return model


def generate_gallery(model, classe, nombre, seed):
    if classe not in CLASSES:
        raise ValueError("Classe inconnue.")
    if isinstance(nombre, bool) or not isinstance(nombre, (int, float)) or not 1 <= nombre <= MAX_IMAGES or int(nombre) != nombre:
        raise ValueError("Choisir entre 1 et 8 images.")
    if isinstance(seed, bool) or not isinstance(seed, (int, float)) or not 0 <= seed <= 2**32 - 1 or int(seed) != seed:
        raise ValueError("La graine doit être un entier entre 0 et 2^32−1.")
    images, _ = generate_conditioned(model, {classe: int(nombre)}, seed=int(seed), batch_size=4)
    return [(np.rint(image * 255).astype(np.uint8), f"{classe} · synthétique {i + 1}")
            for i, image in enumerate(images)]


def build_demo(model):
    import gradio as gr

    with gr.Blocks(title="DermaGen AI — démonstration", analytics_enabled=False) as demo:
        gr.Markdown("# DermaGen AI\n" + DISCLAIMER)
        classe = gr.Dropdown(list(CLASSES), value="df", label="Classe demandée")
        nombre = gr.Slider(1, MAX_IMAGES, value=4, step=1, label="Nombre d'images")
        seed = gr.Number(value=42, precision=0, label="Graine")
        button = gr.Button("Générer")
        gallery = gr.Gallery(label="Images synthétiques", columns=4, interactive=False, format="png")

        def generate(classe, nombre, seed):
            try:
                return generate_gallery(model, classe, nombre, seed)
            except ValueError as exc:
                raise gr.Error(str(exc)) from exc

        button.click(generate, [classe, nombre, seed], gallery, api_name="generate")
    return demo


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--checkpoint", type=Path,
                        help="Modèle conditionnel .keras local, de confiance et déjà entraîné.")
    source.add_argument("--weights", type=Path,
                        help="Poids d'inférence .weights.h5 exportés par le notebook, locaux et de confiance.")
    parser.add_argument("--model", choices=("cvae", "cgan"),
                        help="Type du générateur ; obligatoire avec --weights.")
    args = parser.parse_args()
    if args.weights and not args.model:
        parser.error("--weights exige --model cvae ou cgan.")
    model = (load_generator_weights(args.weights, args.model) if args.weights
             else load_generator(args.checkpoint))
    build_demo(model).launch(share=False, server_name="127.0.0.1", show_api=False)


if __name__ == "__main__":
    main()
