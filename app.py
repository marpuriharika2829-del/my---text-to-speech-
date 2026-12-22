from flask import Flask, render_template, request, send_file
from gtts import gTTS
import io

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/speak', methods=['POST'])
def speak():
    text = request.form['text']
    tts = gTTS(text=text, lang='en')
    audio_bytes = io.BytesIO()
    tts.write_to_fp(audio_bytes)
    audio_bytes.seek(0)
    return send_file(audio_bytes, mimetype='audio/mp3')

if __name__ == '__main__':
    app.run(debug=True)
