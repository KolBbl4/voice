import argparse
import requests
import os
from dotenv import load_dotenv, dotenv_values

load_dotenv()

APIKey = os.getenv('APIKey')
FOLDERId = os.getenv('FOLDERId')
def synthesize(folder_id, iam_token, text):
   url = 'https://tts.api.cloud.yandex.net/speech/v1/tts:synthesize'
   headers = {
    #    'Authorization': 'Bearer ' + iam_token,
       'Authorization': 'Api-Ky ' + iam_token,
   }

   data = {
       'text': text,
       'lang': 'ru-RU',
       'voice': 'ermil',
       'folderId': folder_id
   }

   with requests.post(url, headers=headers, data=data, stream=True) as resp:
       if resp.status_code != 200:
           raise RuntimeError("Invalid response received: code: %d, message: %s" % (resp.status_code, resp.text))

       for chunk in resp.iter_content(chunk_size=None):
           yield chunk

if __name__ == "__main__":

    parser = argparse.ArgumentParser()
    parser.add_argument(APIKey, required=True, help="IAM token")
    parser.add_argument(FOLDERId, required=True, help="Folder id")
    parser.add_argument("Добрый день пользователь", required=True, help="Text for synthesize")
    parser.add_argument("Ermil", required=True, help="Output file name")
    args = parser.parse_args()

    with open(args.output, "wb") as f:
        for audio_content in synthesize(APIKey, FOLDERId, "Привет как дела?"):
            f.write(audio_content)