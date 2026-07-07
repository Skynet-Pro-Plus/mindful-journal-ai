"""Flask application for Mindful Journal AI."""

from __future__ import annotations

import os

from flask import Flask, render_template, request, jsonify

from .prompts import (
    MOODS,
    get_prompt,
    get_random_prompt,
    get_gratitude_prompt,
    analyze_moods,
    analyze_sentiment,
    extract_themes,
    generate_insight,
)

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "mindful-journal-dev")


@app.route("/")
def index():
    """Render the journal dashboard."""
    today_prompt = get_prompt()
    return render_template(
        "index.html",
        today_prompt=today_prompt,
        moods=MOODS,
    )


@app.route("/api/prompt")
def api_prompt():
    """Return a random writing prompt."""
    return jsonify({"prompt": get_random_prompt()})


@app.route("/api/gratitude-prompt")
def api_gratitude_prompt():
    """Return a random gratitude prompt."""
    return jsonify({"prompt": get_gratitude_prompt()})


@app.route("/api/analyze", methods=["POST"])
def api_analyze():
    """Analyze a batch of entries — moods, sentiment, themes, insights."""
    data = request.get_json(silent=True) or {}
    entries = data.get("entries", [])

    mood_analytics = analyze_moods(entries)
    themes = extract_themes(entries, top_n=8)

    # Per-entry insights for the most recent entry
    latest_insight = ""
    if entries:
        latest = sorted(entries, key=lambda e: e.get("date", ""))[-1]
        latest_insight = generate_insight(latest)

    return jsonify({
        "mood_analytics": mood_analytics,
        "themes": themes,
        "latest_insight": latest_insight,
    })


@app.route("/api/sentiment", methods=["POST"])
def api_sentiment():
    """Quick sentiment check on a single text body."""
    data = request.get_json(silent=True) or {}
    text = data.get("text", "")
    result = analyze_sentiment(text)
    return jsonify(result)


@app.route("/welcome")
def welcome():
    """JSON welcome endpoint."""
    return jsonify({
        "app": "Mindful Journal AI",
        "version": "1.0.0",
        "message": "Welcome! Take a moment to reflect and write.",
    })


if __name__ == "__main__":
    app.run(debug=True, port=5000)
