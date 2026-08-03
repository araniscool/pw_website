from flask import Flask, render_template, request
import csv


app = Flask("__name__")

data = []

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/new_note", methods=["GET", "POST"])
def new_note():
    if request.method == "POST":
        date = request.form.get("date")
        venue = request.form.get("venue")
        description = request.form.get("description")

        # file closes after with block
        with open("notes.csv", "w") as file:
            writer = csv.writer(file)
            writer.writerow([date, venue, description])
    return render_template("new_note.html")

@app.route("/notes")
def notes():
    # file closes after with block
    with open("notes.csv", "r") as file:
        reader = csv.reader(file)
        for row in reader:
            if len(row) == 3:
                date = row[0]
                venue = row[1]
                description = row[2]
                data.append([date, venue, description])

            elif len(row) == 2:
                date = row[0]
                venue = row[1]
                data.append([date, venue])

    return render_template("notes.html",date=date, venue=venue, description=description,     data=data)

if __name__ == "__main__":
    app.run(port=5678)
    
