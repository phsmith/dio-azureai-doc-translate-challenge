# DIO Challenge - Azure AI Text Translator

This is a command-line tool that uses Azure AI Translator to translate text from a string or a `.docx` file.

## Prerequisites

- Python 3.x
- An Azure account with an active subscription. [Create an account for free](https://azure.microsoft.com/free/?WT.mc_id=A261C142F).
- An [Azure AI Translator](https://azure.microsoft.com/en-us/products/ai-services/ai-translator) resource. You will need the endpoint, subscription key, and location (region) from your resource.

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/your-username/dio-azureai-text-translator-challenge.git
   cd dio-azureai-text-translator-challenge
   ```

2. Install the required packages:

   ```bash
   pip install -r requirements.txt
   ```

## Usage

You can translate a string or a `.docx` file.

### Translate a string

```bash
python azureai_text_translator.py -t "Hello, world!"
```

### Translate a .docx file

```bash
python azureai_text_translator.py -f /path/to/your/document.docx
```

### Arguments

- `-e`, `--endpoint`: The Azure AI Translator Endpoint.
- `-f`, `--file`: A `.docx` file path to be translated.
- `-l`, `--location`: The Azure AI Translator Region Location. e.g.: `eastus`.
- `-s`, `--subscription-key`: The Azure AI Translator Subscription Key.
- `-t`, `--text`: An inline string to be translated.
- `--target_lang`: The target translation language. e.g.: `en-us` or `pt-br`.

Instead of using arguments, you can create a `.env` file with the following environment variables:

```dotenv
AZUREAI_TRANSLATOR_ENDPOINT="the_translator_endpoint"
AZUREAI_TRANSLATOR_SUBSCRIPTION_KEY="the_translator_subscription_key"
AZUREAI_TRANSLATOR_LOCATION="the_translator_location"
AZUREAI_TRANSLATOR_TARGET_LANGUAGE="the_target_language"
```
