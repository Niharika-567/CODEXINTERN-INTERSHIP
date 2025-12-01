from flask import Flask, render_template, request
from textblob import TextBlob

app = Flask(__name__)


def classify(polarity: float) -> str:
    if polarity > 0.1:
        return 'Positive'
    elif polarity < -0.1:
        return 'Negative'
    else:
        return 'Neutral'


@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        text = request.form.get('text', '').strip()
        if not text:
            error = 'Please enter text to analyze.'
            return render_template('index.html', error=error, text=text)

        blob = TextBlob(text)
        polarity = round(blob.sentiment.polarity, 3)
        subjectivity = round(blob.sentiment.subjectivity, 3)
        label = classify(polarity)

        return render_template('result.html', text=text, polarity=polarity, subjectivity=subjectivity, label=label)

    return render_template('index.html')


if __name__ == '__main__':
    app.run(debug=True)
