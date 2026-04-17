from flask import Flask, render_template, request, redirect
import random

app = Flask(__name__)

colors = ["#f28b82", "#fbbc04", "#fff475", "#ccff90", "#a7ffeb", "#cbf0f8", "#d7aefb"]

# Load notes
def load_notes():
    notes = []
    try:
        with open("notes.txt", "r") as f:
            for line in f:
                title, content, color, pinned = line.strip().split("|")
                notes.append({
                    "title": title,
                    "content": content,
                    "color": color,
                    "pinned": pinned == "True"
                })
    except:
        pass
    return notes

# Save notes
def save_notes(notes):
    with open("notes.txt", "w") as f:
        for note in notes:
            f.write(f"{note['title']}|{note['content']}|{note['color']}|{note['pinned']}\n")

notes = load_notes()

@app.route("/", methods=["GET", "POST"])
def home():
    global notes

    if request.method == "POST":
        title = request.form.get("title")
        content = request.form.get("content")

        notes.append({
            "title": title,
            "content": content,
            "color": random.choice(colors),
            "pinned": False
        })

        save_notes(notes)

    # pinned first
    sorted_notes = sorted(notes, key=lambda x: x["pinned"], reverse=True)

    return render_template("index.html", notes=sorted_notes)

@app.route("/delete/<int:index>")
def delete(index):
    global notes
    if index < len(notes):
        notes.pop(index)
        save_notes(notes)
    return redirect("/")

@app.route("/pin/<int:index>")
def pin(index):
    global notes
    if index < len(notes):
        notes[index]["pinned"] = not notes[index]["pinned"]
        save_notes(notes)
    return redirect("/")

import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
