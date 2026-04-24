from flask import Flask, render_template, request
from openai import OpenAI
import os

app = Flask(__name__)

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# store user preferences
user_data = {}

# ---------------- HOME ----------------
@app.route('/')
def home():
    return render_template("welcome.html")
@app.route('/welcome', methods=['POST'])
def welcome():
    user_data["username"] = request.form.get("username")
    return render_template("setup.html")


# ---------------- SETUP ----------------
@app.route('/setup', methods=['POST'])
def setup():
    user_data["interest"] = request.form.get("interest")
    user_data["relax"] = request.form.get("relax")
    user_data["need"] = request.form.get("need")

    return render_template("mood.html")


# ---------------- MOOD ----------------
@app.route('/mood', methods=['POST'])
def mood():
    mood = request.form.get("mood")
    return generate_result(mood)


# ---------------- AGAIN ----------------
@app.route('/again', methods=['POST'])
def again():
    mood = request.form.get("mood")
    return generate_result(mood)


# ---------------- BREATHING ----------------
@app.route('/breathing')
def breathing():
    return render_template("breathing.html")

# ---------------- BUBBLE GAME ----------------
@app.route('/bubble-game')
def bubble_game():
    return render_template("bubble_game.html")

# ---------------- ASSESSMENT ----------------
@app.route('/assessment')
def assessment():
    return render_template("assessment.html")

# ---------------- RESULT ENGINE ----------------
def generate_result(mood):

    interest = user_data.get("interest", "quotes")

    # LOGIC chooses support type
    if interest == "nature":
        support_type = "visuals"
    elif interest == "music":
        support_type = "music"
    else:
        support_type = "quotes"

    # AI creates human response
    prompt = f"""
    User feels {mood}.
    They usually feel better with {interest}.

    Write a warm, natural, human response.
    Like a caring friend.
    Use 3 short lines.
    Fresh wording.
    """

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            temperature=1.1,
            messages=[
                {"role": "system", "content": "You are a caring emotional wellness companion."},
                {"role": "user", "content": prompt}
            ]
        )

        message = response.choices[0].message.content

    except:
        message = """Hey… today may feel heavy.
You don’t need to fix everything right now.
Let’s take one gentle step 💙"""
    name = user_data.get("username", "Friend")
    message = f"Hi {name} 💙\n\n" + message
    image = None
    audio = None
    music_link = None
    # BEAUTIFUL IMAGES
    if support_type == "visuals":

        if mood == "stressed":
            image = "https://images.unsplash.com/photo-1774637184972-6a12518f12f0?q=80&w=1200&auto=format&fit=crop"

        elif mood == "sad":
            image = "https://images.unsplash.com/photo-1470770841072-f978cf4d019e?w=900"

        elif mood == "happy":
            image = "https://images.unsplash.com/photo-1500530855697-b586d89ba3ee?w=900"

        else:
            image = "https://images.unsplash.com/photo-1493244040629-496f6d136cc3?w=900"

    # MUSIC
    # MUSIC
    elif support_type == "music":

        if mood == "sad":
            music_link = "sad"

        elif mood == "happy":
            music_link = "happy"

        elif mood == "calm":
            music_link = "calm"

        else:
            music_link = "stressed"
    
    return render_template(
        "result.html",
        message=message,
        image=image,
        music_link=music_link,
        mood=mood
    )


if __name__ == "__main__":
    app.run(debug=True)