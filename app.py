from flask import Flask, request, render_template_string
from agent import analyze_repository

app = Flask(__name__)

HTML_TEMPLATE = '''
<!doctype html>
<html>
<body>
    <h1>AI Security Scanner</h1>
        <form method="POST">
                <input type="text" name="repo_url" placeholder="Enter GitHub Repo URL" required>
                        <button type="submit">Scan</button>
                            </form>
                                {% if result %}
                                        <pre>{{ result }}</pre>
                                            {% endif %}
                                            </body>
                                            </html>
                                                return render_template_string(HTML_TEMPLATE, result=result)
                                            '''

@app.route('/', methods=['GET', 'POST'])
def index():
      result = None
      if request.method == 'POST':
                url = request.form['repo_url']
                result = analyze_repository(url)
            return render_template_string(HTML_TEMPLATE, result=result)

if __name__ == '__main__':
      app.run(debug=True)
