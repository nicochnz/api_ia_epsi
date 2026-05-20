import os
import sys
from dotenv import load_dotenv

load_dotenv()

def transcrire_audio(chemin_fichier: str) -> str:
    import azure.cognitiveservices.speech as speechsdk  # lazy import to avoid stdout pollution

    speech_key = os.getenv("AZURE_SPEECH_KEY")
    speech_region = os.getenv("AZURE_SPEECH_REGION")

    speech_config = speechsdk.SpeechConfig(
        subscription=speech_key,
        region=speech_region
    )
    speech_config.speech_recognition_language = "fr-FR"

    audio_config = speechsdk.audio.AudioConfig(filename=chemin_fichier)

    recognizer = speechsdk.SpeechRecognizer(
        speech_config=speech_config,
        audio_config=audio_config
    )

    print("Transcription en cours...", file=sys.stderr)
    result = recognizer.recognize_once_async().get()

    if result.reason == speechsdk.ResultReason.RecognizedSpeech:
        return result.text
    elif result.reason == speechsdk.ResultReason.NoMatch:
        return "Aucune parole détectée dans le fichier audio."
    else:
        return f"Erreur : {result.reason}"