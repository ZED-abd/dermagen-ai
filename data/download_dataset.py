"""Acquire the official DermaMNIST+ 64x64 archive locally; never decode Test."""
import argparse
import hashlib
import os
from pathlib import Path
import tempfile
from urllib.request import urlopen

URL = "https://zenodo.org/records/10519652/files/dermamnist_64.npz?download=1"
MD5 = "b70a2f5635c6199aeaa28c31d7202e1f"
CHUNK = 1024 * 1024
MAX_BYTES = 256 * 1024 * 1024
DEFAULT = Path(__file__).resolve().parent / "dermamnist_64.npz"


def digest(path):
    checksum = hashlib.md5()
    with Path(path).open("rb") as stream:
        for block in iter(lambda: stream.read(CHUNK), b""):
            checksum.update(block)
    return checksum.hexdigest()


def verify(path, expected=MD5):
    if digest(path) != expected:
        raise ValueError("MD5 différent de l'archive officielle DermaMNIST+ 64×64.")
    return Path(path)


def download(destination=DEFAULT, *, expected=MD5):
    """Reuse a valid file, reject an invalid existing file, or verify a fresh download."""
    destination = Path(destination)
    if destination.exists():
        return verify(destination, expected)
    destination.parent.mkdir(parents=True, exist_ok=True)
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(dir=destination.parent, prefix=".dermamnist-", suffix=".part", delete=False) as out:
            temporary = Path(out.name)
            count = 0
            with urlopen(URL, timeout=60) as response:
                for block in iter(lambda: response.read(CHUNK), b""):
                    count += len(block)
                    if count > MAX_BYTES:
                        raise ValueError("Téléchargement dépassant la limite de taille autorisée.")
                    out.write(block)
        verify(temporary, expected)
        if destination.exists():  # Do not replace a file created by another process.
            return verify(destination, expected)
        os.replace(temporary, destination)
        return destination
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--accept-terms", action="store_true",
                        help="Confirmer la lecture des conditions CC BY-NC 4.0, usage pédagogique non commercial.")
    parser.add_argument("--check-only", action="store_true",
                        help="Vérifier les octets du fichier local ; aucun téléchargement.")
    args = parser.parse_args(argv)
    if not args.check_only and not args.accept_terms:
        parser.error("Lire data/README.md puis utiliser --accept-terms pour télécharger.")
    try:
        path = verify(DEFAULT) if args.check_only else download(DEFAULT)
    except (OSError, ValueError) as exc:
        parser.exit(1, f"Échec : {exc}\n")
    print(f"Archive vérifiée : {path.name} (MD5 {MD5}). Aucun tableau Test décodé.")


if __name__ == "__main__":
    main()
