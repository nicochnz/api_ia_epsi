import asyncio
import os
import sys

# On Windows, Python uses \r\n for stdout/stdin by default which breaks MCP stdio transport.
if sys.platform == "win32":
    import msvcrt
    msvcrt.setmode(sys.stdout.fileno(), os.O_BINARY)
    msvcrt.setmode(sys.stdin.fileno(), os.O_BINARY)

from dotenv import load_dotenv
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp import types

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from transcriber import transcrire_audio

load_dotenv(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), ".env"))

app = Server("vocal-transcript-epsi")


@app.list_tools()
async def list_tools() -> list[types.Tool]:
    return [
        types.Tool(
            name="transcrire_audio",
            description=(
                "Transcrit un fichier audio en texte via Azure Speech Services en français (fr-FR). "
                "Retourne le texte transcrit ou un message d'erreur si la transcription échoue."
            ),
            inputSchema={
                "type": "object",
                "properties": {
                    "chemin_fichier": {
                        "type": "string",
                        "description": "Chemin absolu ou relatif vers le fichier audio à transcrire (ex: Enregistrement.wav)",
                    },
                },
                "required": ["chemin_fichier"],
            },
        ),
        types.Tool(
            name="lister_formats_supportes",
            description="Liste les formats de fichiers audio acceptés par le service de transcription.",
            inputSchema={
                "type": "object",
                "properties": {},
            },
        ),
        types.Tool(
            name="verifier_configuration",
            description=(
                "Vérifie que les variables d'environnement Azure Speech Services "
                "(AZURE_SPEECH_KEY et AZURE_SPEECH_REGION) sont correctement définies. "
                "Ne révèle jamais les valeurs des clés, uniquement leur présence."
            ),
            inputSchema={
                "type": "object",
                "properties": {},
            },
        ),
        types.Tool(
            name="obtenir_informations_service",
            description=(
                "Retourne les informations générales sur le service de transcription : "
                "région Azure configurée, langue utilisée, formats audio acceptés."
            ),
            inputSchema={
                "type": "object",
                "properties": {},
            },
        ),
    ]


@app.call_tool()
async def call_tool(name: str, arguments: dict) -> list[types.TextContent]:
    
    # Outil pour transcrire un fichier audio en texte
    if name == "transcrire_audio":
        chemin = arguments.get("chemin_fichier", "")

        if not chemin:
            return [types.TextContent(type="text", text="Erreur : le paramètre 'chemin_fichier' est requis.")]

        try:
            resultat = transcrire_audio(chemin)
            return [types.TextContent(type="text", text=resultat)]
        except Exception as e:
            return [types.TextContent(type="text", text=f"Erreur lors de la transcription : {str(e)}")]

    # Outil pour lister les formats audio supportés
    elif name == "lister_formats_supportes":
        return [types.TextContent(type="text", text="Formats audio supportés : .wav, .mp3")]

    # Outil pour vérifier la configuration des variables d'environnement Azure Speech Services
    elif name == "verifier_configuration":
        key_present = bool(os.getenv("AZURE_SPEECH_KEY"))
        region_present = bool(os.getenv("AZURE_SPEECH_REGION"))

        lignes = ["Configuration Azure Speech Services :"]
        lignes.append(f"  AZURE_SPEECH_KEY    : {'définie' if key_present else 'manquante'}")
        lignes.append(f"  AZURE_SPEECH_REGION : {'définie' if region_present else 'manquante'}")

        if key_present and region_present:
            lignes.append("\nLe service est prêt à être utilisé.")
        else:
            lignes.append("\nCréez un fichier .env avec les variables manquantes avant d'utiliser le service.")

        return [types.TextContent(type="text", text="\n".join(lignes))]
    
    # Outil pour obtenir des informations générales sur le service
    elif name == "obtenir_informations_service":
        region = os.getenv("AZURE_SPEECH_REGION", "non configurée")
        lignes = [
            "Informations sur le service VocalTranscriptEpsi :",
            f"  Région Azure      : {region}",
            f"  Langue            : fr-FR (français)",
            f"  Formats supportés : .wav, .mp3",
        ]
        return [types.TextContent(type="text", text="\n".join(lignes))]

    return [types.TextContent(type="text", text=f"Outil inconnu : {name}")]


async def main():
    async with stdio_server() as (read_stream, write_stream):
        await app.run(read_stream, write_stream, app.create_initialization_options())


if __name__ == "__main__":
    asyncio.run(main())
