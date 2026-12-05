from flask import Flask, render_template, request, redirect
import json 
app = Flask (__name__)

def load_items():
    with open('items.json', 'r') as f:
        items= json.load(f)
    return items 

def save_items(items):
    items=load_items()
    items.append(items)
    with open('items.json', 'w') as f:
        json.dump(items, f, indent=4)
      

@app.route("/")
def home():
    return render_template("index.html")
@app.route("/report", methods=["GET", "POST"])
def report():
    if request.method == "POST":
       item_name = request.form["item_name"]
       item_location= request.form["item_location"]
       item_type = request.form["item_type"]
       item = {
           "name": item_name,
           "location": item_location,
           "type": item_type
       }
         save_items(item)
       

@app.route("/report", methods=["GET"])
if __name__ == "__main__":
    app.run(debug=True)
