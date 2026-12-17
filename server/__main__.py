import subprocess,os,time,copy,threading
from pathlib import Path
subprocess.Popen(["pkill", "-f", "Xvfb"]).wait()
xvfbproc = subprocess.Popen(["Xvfb", ":142", "-screen", "0", "1600x1200x24"])
chroEnv = os.environ.copy()
chroEnv["DISPLAY"] = ":1"
subprocess.Popen(["chromium-browser","about:blank",f"--load-extension={Path(__file__).parent.parent / "ext"}","--disable-fre","--no-default-browser-check","--no-first-run"], env=chroEnv) # launch browser stub
from flask_cors import CORS
from flask import Flask, request
pagehtml = False
app = Flask(__name__)
CORS(app)
proc = None
@app.route("/html")
def hello():
    global pagehtml, proc
    url = request.args.get("url")
    subprocess.Popen(["chromium-browser",url], env=chroEnv) # open URL in existing browser
    while pagehtml == False:
        time.sleep(0) # speedy
    pht = copy.copy(pagehtml)
    pagehtml = False
    return pht
@app.route('/ret', methods=['POST'])
def ret():
    global pagehtml, proc
    pagehtml = request.data
    return ""

if __name__ == "__main__":
    app.run(port=8020)


