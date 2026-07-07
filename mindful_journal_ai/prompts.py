"""Prompt, mood, and insight engine for Mindful Journal AI.

All functions are framework-free for easy unit testing.
"""

from __future__ import annotations

import random
import re
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional

# ---------------------------------------------------------------------------
# Mood definitions
# ---------------------------------------------------------------------------
MOODS: Dict[str, str] = {
    "great": "🤩",
    "happy": "😊",
    "calm": "😌",
    "neutral": "😐",
    "anxious": "😰",
    "sad": "😢",
    "angry": "😠",
    "tired": "😴",
}

MOOD_SCORE: Dict[str, int] = {
    "great": 5,
    "happy": 4,
    "calm": 4,
    "neutral": 3,
    "tired": 2,
    "anxious": 1,
    "sad": 1,
    "angry": 1,
}

# ---------------------------------------------------------------------------
# Writing prompts
# ---------------------------------------------------------------------------
PROMPTS: List[str] = [
    "What are three things you're grateful for today?",
    "Describe a moment today when you felt truly present.",
    "What's something that challenged you, and how did you respond?",
    "If you could give your past self one piece of advice, what would it be?",
    "What does a perfect day look like for you?",
    "Write about a person who has positively influenced your life.",
    "What's one small thing you can do tomorrow to take care of yourself?",
    "Describe a goal you're working toward and your next step.",
    "What emotions came up for you today? Sit with them on the page.",
    "What would you tell a friend who was feeling the way you feel right now?",
    "Write about a place where you feel completely at peace.",
    "What's something you've been avoiding? Why do you think that is?",
    "List five strengths you bring to your relationships.",
    "When do you feel most like yourself?",
    "What boundary do you need to set or honor this week?",
    "Describe your ideal morning routine. What makes it work?",
    "What's a belief you hold that you'd like to explore further?",
    "Write a letter of forgiveness — to yourself or someone else.",
    "What does success mean to you right now?",
    "How have you grown in the past year? Be specific.",
    "What's draining your energy? What's refueling it?",
    "If today were a chapter title, what would it be called?",
    "What's one kind thing you did for someone recently?",
    "What pattern do you notice in your reactions to stress?",
    "Write about something beautiful you noticed today.",
    "What do you need more of in your life? Less of?",
    "Describe a fear you'd like to gently face.",
    "What's your relationship with rest? Do you allow yourself to recharge?",
    "Write about a value you want to live by more intentionally.",
    "What would you do if you knew you couldn't fail?",
]

GRATITUDE_PROMPTS: List[str] = [
    "Something beautiful in nature I noticed…",
    "A person who made a difference today…",
    "A skill or ability I'm thankful for…",
    "A comfort I sometimes take for granted…",
    "A lesson I learned recently…",
    "Something my body did for me today…",
    "A moment of laughter or joy…",
    "A challenge that helped me grow…",
]


# ---------------------------------------------------------------------------
# Prompt selection
# ---------------------------------------------------------------------------
def get_prompt(date: Optional[datetime] = None) -> str:
    """Return a deterministic prompt for the given date (stable per day)."""
    if date is None:
        date = datetime.now(timezone.utc)
    # Use day-of-year as seed so the prompt is stable for a given day
    day_of_year = date.timetuple().tm_yday
    return PROMPTS[day_of_year % len(PROMPTS)]


def get_random_prompt() -> str:
    """Return a random prompt for a 'surprise me' feature."""
    return random.choice(PROMPTS)


def get_gratitude_prompt() -> str:
    """Return a random gratitude prompt."""
    return random.choice(GRATITUDE_PROMPTS)


# ---------------------------------------------------------------------------
# Mood analytics
# ---------------------------------------------------------------------------
def analyze_moods(entries: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Return mood analytics from a list of journal entries.

    Each entry should have a ``mood`` key with one of the MOODS values.
    """
    if not entries:
        return {
            "average_score": 0.0,
            "mood_counts": {},
            "dominant_mood": None,
            "trend": "stable",
            "total_entries": 0,
        }

    mood_counts: Dict[str, int] = {}
    scores: List[int] = []
    chronological: List[Dict[str, Any]] = sorted(entries, key=lambda e: e.get("date", ""))

    for entry in chronological:
        mood = entry.get("mood", "neutral")
        mood_counts[mood] = mood_counts.get(mood, 0) + 1
        scores.append(MOOD_SCORE.get(mood, 3))

    avg = sum(scores) / len(scores) if scores else 0.0
    dominant = max(mood_counts, key=mood_counts.get) if mood_counts else None

    # Trend: compare first half vs second half average
    trend = "stable"
    if len(scores) >= 4:
        mid = len(scores) // 2
        first_half = sum(scores[:mid]) / mid
        second_half = sum(scores[mid:]) / (len(scores) - mid)
        if second_half > first_half + 0.5:
            trend = "improving"
        elif second_half < first_half - 0.5:
            trend = "declining"

    return {
        "average_score": round(avg, 2),
        "mood_counts": mood_counts,
        "dominant_mood": dominant,
        "trend": trend,
        "total_entries": len(entries),
    }


# ---------------------------------------------------------------------------
# Simple keyword-based sentiment (no external deps)
# ---------------------------------------------------------------------------
POSITIVE_WORDS = {
    "happy", "joy", "grateful", "love", "wonderful", "great", "excited",
    "peaceful", "calm", "content", "hopeful", "proud", "accomplished",
    "beautiful", "amazing", "fantastic", "blessed", "thankful", "smile",
    "laugh", "success", "good", "positive", "inspired", "motivated",
}

NEGATIVE_WORDS = {
    "sad", "angry", "frustrated", "anxious", "worried", "stressed",
    "depressed", "lonely", "afraid", "tired", "exhausted", "overwhelmed",
    "hate", "terrible", "awful", "horrible", "pain", "hurt", "difficult",
    "struggle", "fail", "negative", "hopeless", "lost", "confused",
}


def analyze_sentiment(text: str) -> Dict[str, Any]:
    """Return a simple sentiment breakdown based on keyword matching."""
    if not text or not text.strip():
        return {"score": 0, "label": "neutral", "positive_count": 0, "negative_count": 0}

    words = re.findall(r"\b[a-zA-Z]+\b", text.lower())
    pos = sum(1 for w in words if w in POSITIVE_WORDS)
    neg = sum(1 for w in words if w in NEGATIVE_WORDS)

    total = pos + neg
    if total == 0:
        score = 0
    else:
        score = round((pos - neg) / total, 2)

    if score > 0.15:
        label = "positive"
    elif score < -0.15:
        label = "negative"
    else:
        label = "neutral"

    return {
        "score": score,
        "label": label,
        "positive_count": pos,
        "negative_count": neg,
    }


def extract_themes(entries: List[Dict[str, Any]], top_n: int = 5) -> List[Dict[str, Any]]:
    """Extract recurring word themes from journal entries (excluding stopwords)."""
    stopwords = {
        "the", "a", "an", "and", "or", "but", "in", "on", "at", "to",
        "for", "of", "with", "by", "from", "is", "was", "are", "were",
        "be", "been", "being", "have", "has", "had", "do", "does", "did",
        "will", "would", "could", "should", "may", "might", "must", "can",
        "this", "that", "these", "those", "i", "me", "my", "we", "us",
        "our", "you", "your", "he", "him", "his", "she", "her", "it",
        "its", "they", "them", "their", "what", "which", "who", "when",
        "where", "why", "how", "all", "each", "every", "some", "any",
        "no", "not", "as", "if", "then", "than", "also", "just", "so",
        "very", "too", "more", "most", "much", "many", "such", "about",
        "into", "through", "during", "before", "after", "above", "below",
        "up", "down", "out", "off", "over", "under", "again", "further",
        "here", "there", "am", "feel", "felt", "really", "one", "two",
        "get", "got", "like", "even", "still", "only", "know", "think",
        "thought", "want", "need", "went", "come", "came", "make", "made",
        "see", "seen", "say", "said", "day", "today", "time", "now",
        "going", "back", "thing", "things", "way", "well",
    }

    word_freq: Dict[str, int] = {}
    for entry in entries:
        content = entry.get("content", "") or ""
        words = re.findall(r"\b[a-zA-Z]{3,}\b", content.lower())
        for w in words:
            if w not in stopwords:
                word_freq[w] = word_freq.get(w, 0) + 1

    sorted_themes = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)[:top_n]
    return [{"word": word, "count": count} for word, count in sorted_themes]


def generate_insight(entry: Dict[str, Any]) -> str:
    """Generate a short reflection insight for a single entry."""
    content = entry.get("content", "") or ""
    mood = entry.get("mood", "neutral")
    sentiment = analyze_sentiment(content)

    insights: List[str] = []

    if sentiment["label"] == "positive" and MOOD_SCORE.get(mood, 3) >= 4:
        insights.append("✨ Your writing radiates positivity — great energy today!")
    elif sentiment["label"] == "negative" and MOOD_SCORE.get(mood, 3) <= 2:
        insights.append("💙 It takes courage to express difficult emotions. Be gentle with yourself.")
    elif sentiment["label"] == "positive":
        insights.append("🌱 Your words carry a positive undertone even on challenging days.")
    elif sentiment["label"] == "negative":
        insights.append("🌿 Naming what's hard is the first step. Consider what small comfort you can offer yourself.")
    else:
        insights.append("📝 You're building a reflective practice — consistency matters more than perfection.")

    if sentiment["positive_count"] > 0 and sentiment["positive_count"] > sentiment["negative_count"]:
        insights.append("🧡 You focused more on what's going well than what's difficult.")

    return " ".join(insights)
