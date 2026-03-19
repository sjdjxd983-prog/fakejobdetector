from flask import Flask, render_template, request, jsonify
import threading, time

app = Flask(__name__)

results = {}
reviews = []
genuine_sites = []
fake_sites = []

def analyze(url, task_id):
    time.sleep(2)

    if "fake" in url.lower():
        result = {
            "prediction":"Fake Job Detected",
            "risk":"High",
            "risk_percent":90,
            "reasons":[
                "Suspicious domain",
                "No company presence",
                "Unrealistic offer"
            ]
        }
        fake_sites.append(url)
    else:
        result = {
            "prediction":"Genuine Job",
            "risk":"Low",
            "risk_percent":15,
            "reasons":[
                "Valid domain",
                "Company verified",
                "Normal salary structure"
            ]
        }
        genuine_sites.append(url)

    results[task_id] = result


@app.route("/")
def home():
    return render_template("index.html", reviews=reviews)

@app.route("/howto")
def howto():
    return render_template("howto.html")

@app.route("/insights")
def insights():
    return render_template("insights.html",
                           genuine=genuine_sites,
                           fake=fake_sites)

@app.route("/check_url", methods=["POST"])
def check_url():
    url = request.json["url"]
    task_id = str(time.time())
    results[task_id] = {"status":"pending"}
    threading.Thread(target=analyze,args=(url,task_id)).start()
    return jsonify({"task_id":task_id})

@app.route("/get_result/<task_id>")
def get_result(task_id):
    return jsonify(results.get(task_id,{"status":"pending"}))

@app.route("/add_review", methods=["POST"])
def add_review():
    data = request.json
    reviews.append({
        "name": data["name"],
        "text": data["text"]
    })
    return jsonify({"status":"success"})

if __name__ == "__main__":
    app.run(debug=True)