from flask import Flask, request, redirect, url_for, render_template_string
import hashlib

app = Flask(__name__)

# 🔐 Hash function (answers hidden)
def h(text):
    return hashlib.sha256(text.lower().encode()).hexdigest()

# QUESTIONS (CHANGE TEXT ONLY – KEEP ANSWERS LOGIC)
quiz = [
    {"q": "What is my favorite color?", "a": h("pink")},
    {"q": "Where did we first meet?", "a": h("6th block")},
    {"q": "What do I lovingly call you?", "a": h("bujoda")},
    {"q": "Which month is special to us?", "a": h("November")},
    {"q": "Do I love you? (yes/no)", "a": h("yes")},
    {"q": "When did I propose you?", "a": h("march 15")},
    {"q": "When did you kiss me first?", "a": h("Feb 22")},
    {"q": "What emoji represents us?", "a": h("heart")},
    {"q": "What are our dream place to visit in future? (yes/no)", "a": h("Paris")},
    {"q": "Will you be my Valentine?", "a": h("yes")}
]

PAGE = """
<!DOCTYPE html>
<html>
<head>
<title>Valentine Quiz 💖</title>
<meta name="viewport" content="width=device-width, initial-scale=1">

<style>
body {
    margin: 0;
    height: 100vh;
    background: linear-gradient(135deg, #ff5f6d, #ffc371);
    font-family: 'Segoe UI', sans-serif;
    overflow: hidden;
}

.container {
    max-width: 90%;
    width: 400px;
    margin: auto;
    margin-top: 15vh;
    background: rgba(255,255,255,0.2);
    padding: 25px;
    border-radius: 20px;
    text-align: center;
    color: white;
}

input {
    width: 90%;
    padding: 12px;
    border-radius: 10px;
    border: none;
    font-size: 16px;
}

button {
    margin-top: 20px;
    padding: 12px 30px;
    border-radius: 30px;
    border: none;
    background: crimson;
    color: white;
    font-size: 18px;
}

.error {
    color: yellow;
    margin-top: 15px;
}

.heart {
    position: fixed;
    bottom: -10px;
    color: rgba(255,255,255,0.7);
    font-size: 20px;
    animation: float 6s infinite ease-in;
}

@keyframes float {
    0% { transform: translateY(0); opacity: 1; }
    100% { transform: translateY(-110vh); opacity: 0; }
}
</style>
</head>

<body>

<audio autoplay loop>
<source src="https://cdn.pixabay.com/audio/2023/03/06/audio_5b5b5d9a3f.mp3" type="audio/mpeg">
</audio>

<script>
for(let i=0;i<20;i++){
    let h=document.createElement("div");
    h.className="heart";
    h.innerHTML="❤️";
    h.style.left=Math.random()*100+"vw";
    h.style.animationDuration=(Math.random()*3+4)+"s";
    document.body.appendChild(h);
}
</script>

<div class="container">
    <h2>Question {{num}} 💕</h2>
    <p>{{question}}</p>

    <form method="post">
        <input type="text" name="answer" placeholder="Your answer..." required>
        <br>
        <button>Submit ❤️</button>
    </form>

    {% if error %}
        <div class="error">{{error}}</div>
    {% endif %}
</div>

</body>
</html>
"""

FINAL_PAGE = """
<!DOCTYPE html>
<html>
<head>
<title>My Valentine ❤️</title>
<meta name="viewport" content="width=device-width, initial-scale=1">

<style>
body {
    height: 100vh;
    background: radial-gradient(circle, #ff0000, #7a0000);
    text-align: center;
    color: white;
    font-family: 'Segoe UI', sans-serif;
}

h1 {
    margin-top: 25vh;
    font-size: 40px;
}

.heart {
    font-size: 90px;
    animation: pulse 1.5s infinite;
}

@keyframes pulse {
    0% { transform: scale(1); }
    50% { transform: scale(1.2); }
    100% { transform: scale(1); }
}
</style>
</head>

<body>
<h1>
You are my Valentine 💖<br>
My Better Half<br>
<b>Bujoda</b>
</h1>

<div class="heart">❤️</div>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
@app.route("/q/<int:i>", methods=["GET", "POST"])
def quiz_page(i=0):
    if i >= len(quiz):
        return render_template_string(FINAL_PAGE)

    error = None
    if request.method == "POST":
        ans = request.form["answer"].strip().lower()
        if h(ans) == quiz[i]["a"]:
            return redirect(url_for("quiz_page", i=i+1))
        else:
            error = "Wrong answer 😢 Try again!"

    return render_template_string(
        PAGE,
        num=i+1,
        question=quiz[i]["q"],
        error=error
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
