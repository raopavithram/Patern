from flask import Flask, render_template, request
import time

app = Flask(__name__)

def search_function(txt, pat):

    m = len(txt)
    n = len(pat)

    for i in range(m - n + 1):

        if txt[i:i+n] == pat:
            return i

    return -1

@app.route("/", methods=["GET", "POST"])
def home():

    result = None
    execution_time = None

    if request.method == "POST":

        txt = request.form["text"]
        pat = request.form["pattern"]

        stime = time.time()

        result = search_function(txt, pat)

        etime = time.time()

        execution_time = etime - stime

    return render_template(
        "index.html",
        result=result,
        execution_time=execution_time
    )

if __name__ == "__main__":
    app.run(debug=True)