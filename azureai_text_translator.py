#!/usr/bin/env python

import os
from argparse import ArgumentParser

from azure.ai.translation.text import TextTranslationClient
from azure.core.credentials import AzureKeyCredential
from azure.core.exceptions import HttpResponseError
from docx import Document
from dotenv import load_dotenv

load_dotenv()

args_parser = ArgumentParser()
args_parser.add_argument(
    "-e",
    "--endpoint",
    default=os.environ.get("AZUREAI_TRANSLATOR_ENDPOINT"),
    help="The Azure AI Translator Endpoint.",
)
args_parser.add_argument(
    "-f",
    "--file",
    help="A .docx file path to be translated.",
)
args_parser.add_argument(
    "-l",
    "--location",
    default=os.environ.get("AZUREAI_TRANSLATOR_LOCATION"),
    help="The Azure AI Translator Region Location. e.g.: eastus",
)
args_parser.add_argument(
    "-s",
    "--subscription-key",
    default=os.environ.get("AZUREAI_TRANSLATOR_SUBSCRIPTION_KEY"),
    help="The Azure AI Translator Subscription Key.",
)
args_parser.add_argument("-t", "--text", help="A inline string to be translated.")
args_parser.add_argument(
    "--target_lang",
    default=os.environ.get("AZUREAI_TRANSLATOR_TARGET_LANGUAGE"),
    help="The target translation language. e.g.: en-us or pt-br",
)
args = args_parser.parse_args()
text = []

for arg, value in args.__dict__.items():
    if arg not in ["file", "text"] and value is None:
        exit(args_parser.print_usage())

if args.file is not None:
    doc = Document(args.file)
    for paragraph in doc.paragraphs:
        text.append(paragraph.text)
elif args.text is not None:
    text = [args.text]
else:
    args_parser.error("-f/--file or -t/--text are required.")

azureai_translator_translate_url = args.endpoint + "/translate"
azureai_translator_client = TextTranslationClient(
    credential=AzureKeyCredential(args.subscription_key),
    region=args.location,
)

try:
    response = azureai_translator_client.translate(
        boy=text, to_language=[args.target_lang]
    )

    if response:
        print("Result:\n\n")

        for result in response:
            for translated_text in result.translations:
                print(translated_text.text)
except HttpResponseError as exception:
    if exception.error is not None:
        print(f"Error({exception.error.code}): {exception.error.message}")
    raise
except Exception as error:
    print(f"Error: {error}")
