import subprocess
from pathlib import Path

from flask_cors import CORS
from flask import Flask, request
pagehtml = ""
app = Flask(__name__)
CORS(app)
proc = None
@app.route("/html")
def hello():
    global pagehtml, proc
    url = request.args.get("url")
    proc = subprocess.Popen(["chromium-browser",url, f"--load-extension={Path(__file__).parent.parent / "ext"}"])
    proc.wait()
    return pagehtml
@app.route('/ret', methods=['POST'])
def ret():
    global pagehtml, proc
    pagehtml = request.data
    # subprocess.call(["pkill", "-f","chromium-browser"])
    proc.kill()
    return ""

if __name__ == "__main__":
    app.run(port=8020)