import subprocess,os,time
subprocess.Popen(["pkill", "-f", "Xvfb"]).wait()
subprocess.Popen(["Xvfb", ":142", "-screen", "0", "1600x1200x24")
chroEnv = os.environ.copy()
chroEnv["DISPLAY"] = ":142"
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
    print(chroEnv["DISPLAY"])
    proc = subprocess.Popen(["chromium-browser",url, f"--load-extension={Path(__file__).parent.parent / "ext"}"], env=chroEnv)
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
