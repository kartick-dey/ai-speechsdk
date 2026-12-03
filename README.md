# Azure AI Speech SDK Examples

This repository contains two small Python examples that use the Azure AI Speech
SDK:

- **Speech-to-text:** converts live microphone audio into recognized text.
- **Text-to-speech:** sends typed text to Azure and plays it through the default
  speaker.

## Prerequisites

- Python 3.9 or newer
- An Azure AI Speech or Azure AI Foundry Speech resource
- A microphone and speakers or headphones
- Microphone and audio permissions enabled for the terminal or IDE

## Installation

Clone the repository and create a virtual environment:

```bash
git clone https://github.com/kartick-dey/ai-speechsdk.git
cd ai-speechsdk

python3 -m venv venv
source venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

On Windows, activate the virtual environment with:

```powershell
venv\Scripts\activate
```

## Configure Azure credentials

Create a `.env` file in the repository root for speech-to-text:

```dotenv
ENDPOINT_URL=https://<your-resource>.cognitiveservices.azure.com/
SPEECH_KEY=<your-speech-resource-key>
```

Set the following environment variables for text-to-speech:

```dotenv
ENDPOINT=https://<your-resource>.cognitiveservices.azure.com/
FOUNDRY_KEY=<your-speech-resource-key>
```

You can put all variables in the same `.env` file:

```dotenv
ENDPOINT_URL=https://<your-resource>.cognitiveservices.azure.com/
SPEECH_KEY=<your-speech-resource-key>

ENDPOINT=https://<your-resource>.cognitiveservices.azure.com/
FOUNDRY_KEY=<your-speech-resource-key>
```

Both scripts use the Azure Speech SDK endpoint-based configuration. Use the
endpoint and key from the Azure resource you intend to use. The `.env` file is
ignored by Git; never commit API keys or other secrets.

## Speech-to-text

Run:

```bash
python speech-to-text.py
```

The program opens the default microphone and listens continuously. Recognized
text is printed as it becomes available:

```text
Say something...
Recognized: hello
```

Recognition cancellation and Azure Speech SDK errors are printed to the
terminal. Stop the program with `Ctrl+C`.

## Text-to-speech

Run:

```bash
python text-to-speech.py
```

Enter text at the prompt and press Enter. The text is spoken through the default
speaker using `en-US-Ava:DragonHDLatestNeural`.

```text
Enter some text that you want to speak >
Hello from Azure Speech
Speech synthesized for text [Hello from Azure Speech]
```

Synthesis cancellation and error details are printed if Azure cannot complete
the request.

## Environment variable reference

| Script | Variable | Purpose |
|---|---|---|
| `speech-to-text.py` | `ENDPOINT_URL` | Azure Speech resource endpoint |
| `speech-to-text.py` | `SPEECH_KEY` | Azure Speech resource key |
| `text-to-speech.py` | `ENDPOINT` | Azure Speech or Foundry endpoint |
| `text-to-speech.py` | `FOUNDRY_KEY` | Azure Speech resource key |

## Troubleshooting

- **No audio input or output:** verify that the default microphone and speaker
  are set correctly in your operating system.
- **Microphone permission denied:** grant microphone access to the terminal or
  IDE and restart the script.
- **Authentication or endpoint error:** confirm that the key belongs to the
  resource identified by the endpoint and that the variable names match the
  script being run.
- **No module named `azure`:** activate the virtual environment and reinstall
  the dependencies with `python -m pip install -r requirements.txt`.

## Dependencies

The pinned dependencies are listed in
[`requirements.txt`](requirements.txt). The main runtime dependency is
`azure-cognitiveservices-speech`.