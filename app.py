from flask import Flask, request, render_template_string
from deep_translator import GoogleTranslator

app = Flask(__name__)

TEMPLATE = """
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Urdu → Tamil Dictionary</title>
  <style>
    body { font-family: sans-serif; padding: 40px; background: #f7f7f7; }
    form { margin-bottom: 20px; }
    input { padding: 8px; font-size: 1.2em; }
    button { padding: 8px 12px; font-size: 1em; }
    .result { background: white; padding: 20px; border-radius: 8px; box-shadow: 0 0 10px #ccc; }
  </style>
</head>
<body>
  <h2>🔤 Urdu → Tamil Dictionary</h2>
  <form method="get">
    <input name="q" placeholder="Type Urdu word..." value="{{q|default('')}}" autofocus>
    <button>Translate</button>
  </form>
  {% if result %}
  <div class="result">
    <b>{{q}}</b> → {{result}}
  </div>
  {% endif %}
</body>
</html>
"""

@app.route("/", methods=["GET"])
def home():
    q = request.args.get("q", "").strip()
    result = ""
    if q:
        try:
            result = GoogleTranslator(source="ur", target="ta").translate(q)
        except Exception as e:
            result = "⚠️ Translation error"
            print(e)
    return render_template_string(TEMPLATE, q=q, result=result)

if __name__ == "__main__":
    app.run(debug=True)
