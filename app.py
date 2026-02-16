from flask import Flask, request, render_template_string
from checker import analyze

app = Flask(__name__)

HTML = """
<h2>Password Strength Checker</h2>
<form method="post">
    <input type="text" name="password">
    <input type="submit">
</form>

{% if result %}
<h3>Result:</h3>
<ul>
{% for k,v in result.items() %}
<li><b>{{k}}</b>: {{v}}</li>
{% endfor %}
</ul>
{% endif %}
"""

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    if request.method == "POST":
        password = request.form["password"]
        result = analyze(password)
    return render_template_string(HTML, result=result)

if __name__ == "__main__":
    app.run(debug=True)
