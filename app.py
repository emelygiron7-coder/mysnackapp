from flask import Flask, render_template, request

app = Flask(__name__)

def get_snack(time, hunger, mood):
    # Base logic
    if time == "morning":
        if hunger == "light":
            snack = "a small yogurt with berries 💗"
        elif hunger == "moderate":
            snack = "a peanut butter toast with banana slices 😊"
        else:
            snack = "a warm oatmeal bowl with nuts and fruit 🌞"

    elif time == "afternoon":
        if hunger == "light":
            snack = "hummus with carrot sticks or pita chips ✨"
        elif hunger == "moderate":
            snack = "a cheese + crackers plate 🍇"
        else:
            snack = "a protein bowl or avocado toast 🥑"

    else:  # evening
        if hunger == "light":
            snack = "a chamomile tea with a light cookie 🌙"
        elif hunger == "moderate":
            snack = "a warm soup cup or grilled cheese corner 🍞"
        else:
            snack = "a comforting rice bowl or veggie pasta 🍝"

    # Add mood-based enhancement
    mood_message = ""
    if mood == "stressed":
        mood_message = " Since you're stressed, something calming may help 💗"
    elif mood == "tired":
        mood_message = " A gentle energy boost could feel nice ✨"
    elif mood == "focused":
        mood_message = " A focus-friendly snack can support your productivity 📘"
    elif mood == "happy":
        mood_message = " Something fun can celebrate your good mood 🎀"
    elif mood == "bored":
        mood_message = " A crunchy or exciting snack might brighten the moment 💕"

    return f"We recommend {snack}.{mood_message}"

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/snack")
def snack():
    return render_template("snack.html")

@app.route("/result", methods=["POST"])
def result():
    time = request.form["time"]
    hunger = request.form["hunger"]
    mood = request.form["mood"]

    message = get_snack(time, hunger, mood)
    return render_template("result.html", message=message)

if __name__ == "__main__":
    app.run(debug=True, port=5002)