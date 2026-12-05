from flask import Flask, render_template, request, redirect
from pathlib import Path
import json

app = Flask(__name__)
ITEMS_FILE = Path(__file__).resolve().parent / "items.json"

def load_items():
    with ITEMS_FILE.open("r") as f:
        return json.load(f)

def save_items(items):
    existing_items = load_items()
    existing_items.append(items)
    with ITEMS_FILE.open("w") as f:
        json.dump(existing_items, f, indent=4)
      

@app.route("/")
def home():
    return render_template("index.html", items=load_items())
@app.route("/report", methods=["GET", "POST"])
def report():
    if request.method == "POST":
       item_name = request.form["item_name"]
       item_location= request.form["item_location"]
       item_type = request.form["item_type"]
       item_phone = request.form["item_phone"]
       item = {
           "name": item_name,
           "location": item_location,
           "type": item_type,
           "phone": item_phone
       }
       save_items(item)
       return redirect("/")

    return render_template("report.html")
@app.route("/delete/<int:item_index>", methods=["POST"])
def delete_item(item_index):
    items = load_items()
    if 0 <= item_index < len(items):
        items.pop(item_index)
        with ITEMS_FILE.open("w") as f:
            json.dump(items, f, indent=4)
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)
       

