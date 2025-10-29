# Text-to-Speech Examples (Azure, Google, Deepgram)

This repo contains simple Python scripts to synthesize speech from text using:
- Google Cloud Text-to-Speech (`GOOGLE_text_to_speech.py`)
- Azure Cognitive Services Speech (`AZURE_text_to_speech.py`)
- Deepgram TTS (`DEEPGRAM_text_to_speech.py`)

Each script includes sample tweets in both unnormalized and normalized forms and writes audio files to output folders.

## Prerequisites
- Python 3.10+ and `pip`
- Provider credentials for the services you want to use

## Setup
1) Create and activate a virtual environment
   - PowerShell (Windows):
     - `python -m venv .venv`
     - `./.venv/Scripts/Activate.ps1`
2) Install dependencies
   - `pip install -r requirements.txt`
3) Create a `.env` file in the project root with any of the following (as needed):
   - Google TTS
     - `GOOGLE_APPLICATION_CREDENTIALS=path\to\gcp_key.json` (service account JSON with Text-to-Speech enabled)
   - Azure TTS
     - `AZURE_TTS_KEY=your_azure_key`
     - `AZURE_TTS_REGION=your_azure_region` (e.g., `eastus`)
   - Deepgram TTS
     - `DEEPGRAM_API=your_deepgram_api_key`


## Folder Conventions (Unnormalized vs Normalized)
- Unnormalized speech outputs
  - Google: `googleTTSOutput/`
  - Azure: `azureTTSOutput/`
  - Deepgram: `deepgramTTSOutput/`
- Normalized speech outputs
  - Google: `Normalized_googleTTSOutput/`
  - Azure: `Normalized_azureTTSOutput/`

