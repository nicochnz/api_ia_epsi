import argparse
from transcriber import transcrire_audio

def main():
    parser = argparse.ArgumentParser(description="VocalTranscriptEpsi - Transcription audio")
    parser.add_argument("--audio", required=True, help="Chemin vers le fichier audio (.wav)")
    args = parser.parse_args()

    texte = transcrire_audio(args.audio)
    print("\n📝 Transcription :")
    print(texte)

if __name__ == "__main__":
    main()