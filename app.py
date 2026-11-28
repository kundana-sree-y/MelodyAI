
from flask import Flask, render_template, request, jsonify
from music_engine import generate_music
import os
import uuid

app = Flask(__name__)

AUDIO_FOLDER = os.path.join("static", "audio")
os.makedirs(AUDIO_FOLDER, exist_ok=True)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate():
    try:
        data = request.get_json()

        mood = data.get("mood", "Relaxed")
        genre = data.get("genre", "Ambient")
        bpm = int(data.get("bpm", 85))
        duration = int(data.get("duration", 30))

        # Validate user inputs
        allowed_moods = [
            "Happy", "Sad", "Relaxed", "Energetic", "Dreamy"
        ]

        allowed_genres = [
            "Classical", "Ambient", "Electronic", "Jazz", "Cinematic"
        ]

        if mood not in allowed_moods:
            return jsonify({"error": "Invalid mood selected."}), 400

        if genre not in allowed_genres:
            return jsonify({"error": "Invalid genre selected."}), 400

        if not 40 <= bpm <= 180:
            return jsonify({"error": "BPM must be between 40 and 180."}), 400

        if not 10 <= duration <= 60:
            return jsonify({"error": "Duration must be between 10 and 60 seconds."}), 400

        filename = f"melody_{uuid.uuid4().hex[:10]}.wav"
        filepath = os.path.join(AUDIO_FOLDER, filename)

        result = generate_music(
            mood=mood,
            genre=genre,
            bpm=bpm,
            duration=duration,
            filename=filepath
        )

        result["audio_url"] = f"/static/audio/{filename}"

        return jsonify(result)

    except Exception as e:
        app.logger.exception("Music generation failed")
        return jsonify({"error": "Music generation failed. Please try again."}), 500


if __name__ == "__main__":
    app.run(debug=True)
