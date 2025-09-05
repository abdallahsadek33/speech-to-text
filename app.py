from flask import Flask, request, jsonify, render_template
from flask_talisman import Talisman  # استيراد Flask-Talisman
import speech_recognition as sr
import io

app = Flask(__name__)

# إعداد Flask-Talisman مع سياسة CSP
Talisman(app, content_security_policy={
    'default-src': ["'self'"],
    'script-src': ["'self'", "'unsafe-inline'"],  # استخدام unsafe-inline فقط إذا كان ذلك ضروريًا
})

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/convert', methods=['POST'])
def convert_speech():
    audio_file = request.files['audio_data']
    recognizer = sr.Recognizer()

    with sr.AudioFile(audio_file) as source:
        audio = recognizer.record(source)
        try:
            text = recognizer.recognize_google(audio, language='ar-EG,en-US')
            return jsonify({'text': text})
        except sr.UnknownValueError:
            return jsonify({'error': 'لم أستطع فهم الصوت.'}), 400
        except sr.RequestError:
            return jsonify({'error': 'حدث خطأ أثناء الاتصال بخدمة التعرف على الصوت.'}), 500

if __name__ == '__main__':
    app.run(debug=True)
