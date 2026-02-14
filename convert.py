import os
import subprocess
import time
import requests
from dotenv import load_dotenv, dotenv_values

load_dotenv()



root_path = os.path.dirname(__file__)
target_path = 'E:'
APIKey = os.getenv('APIKey')
FOLDERId = os.getenv('FOLDERId') 

 
def synthesize(text):
    url = 'https://tts.api.cloud.yandex.net/speech/v1/tts:synthesize'
    # headers = {'Authorization': 'Bearer ' + toke}
    headers = {'Authorization': 'Api-Key ' + APIKey,}
    data = {
        'folderId': FOLDERId,
        'text': text,
        'lang': 'ru-RU',
        # 'format':'alena', # премиум - жрет в 10 раз больше денег
        'voice':'ermil', # oksana
        # 'emotion':'evil',
        'speed':'1',
        # по умолчанию конвертит в oggopus, кот никто не понимает, зато занимат мало места
        'format': 'mp3',
        'sampleRateHertz': 48000,
    }
 
    with requests.post(url, headers=headers, data=data, stream=True) as resp:
        if resp.status_code != 200:
            raise RuntimeError("Invalid response received: code: %d, message: %s" % (resp.status_code, resp.text))
 
        for chunk in resp.iter_content(chunk_size=None):
            yield chunk
 
def write_file(text):
    """
    Пишет чанки в вайл
    :param text:
    :return:
    """
    filename = str(int(time.time()))
    with open(filename + ".mp3", "wb") as f:
        for audio_content in synthesize(text):
            f.write(audio_content)
 
    time.sleep(2)
 
    return filename
 
def convert(filename):
    """
    Для конверсии в wav
    :param filename:
    :return:
    """
    # собираю команду конвертации
    cmd = " ".join([
        root_path + "\sox\sox.exe",
        "-r 48000 -b 16 -e signed-integer -c 1",
        target_path + filename + ".raw",
        target_path + filename + ".wav",
        ])
 
    # выполняю команду конвертации
    subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True)
 
def read_text():
    """
    Читаю текстовый файл
    :return:
    """
    with open("text.txt", "r", encoding="UTF-8") as f:
        text = f.read()
 
    return text
if __name__ == "__main__":
    
    # convert()
    write_file(read_text())
 