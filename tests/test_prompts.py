"""Tests for the Mindful Journal AI prompts module."""

import os
import sys
from datetime import datetime, timezone

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from mindful_journal_ai.prompts import (
    MOODS,
    MOOD_SCORE,
    PROMPTS,
    GRATITUDE_PROMPTS,
    get_prompt,
    get_random_prompt,
    get_gratitude_prompt,
    analyze_moods,
    analyze_sentiment,
    extract_themes,
    generate_insight,
)


def test_moods_populated():
    """MOODS dict should have common mood keys."""
    assert "happy" in MOODS
    assert "sad" in MOODS
    assert len(MOODS) >= 5


def test_mood_score_complete():
    """Every mood in MOODS should have a corresponding score."""
    for mood in MOODS:
        assert mood in MOOD_SCORE


def test_get_prompt_deterministic():
    """Same date should return the same prompt."""
    date = datetime(2025, 6, 15, tzinfo=timezone.utc)
    p1 = get_prompt(date)
    p2 = get_prompt(date)
    assert p1 == p2
    assert p1 in PROMPTS


def test_get_prompt_different_days():
    """Different days may return different prompts."""
    d1 = datetime(2025, 1, 1, tzinfo=timezone.utc)
    d2 = datetime(2025, 1, 2, tzinfo=timezone.utc)
    # They might be the same, so just check they're valid prompts
    assert get_prompt(d1) in PROMPTS
    assert get_prompt(d2) in PROMPTS


def test_get_random_prompt():
    p = get_random_prompt()
    assert p in PROMPTS


def test_get_gratitude_prompt():
    p = get_gratitude_prompt()
    assert p in GRATITUDE_PROMPTS


def test_prompts_not_empty():
    assert len(PROMPTS) >= 10
    assert len(GRATITUDE_PROMPTS) >= 3


def test_analyze_moods_empty():
    result = analyze_moods([])
    assert result["total_entries"] == 0
    assert result["average_score"] == 0.0
    assert result["dominant_mood"] is None
    assert result["trend"] == "stable"


def test_analyze_moods_basic():
    entries = [
        {"mood": "happy", "date": "2025-01-01"},
        {"mood": "sad", "date": "2025-01-02"},
        {"mood": "neutral", "date": "2025-01-03"},
    ]
    result = analyze_moods(entries)
    assert result["total_entries"] == 3
    assert result["average_score"] > 0
    assert result["dominant_mood"] is not None
    assert result["mood_counts"]["happy"] == 1


def test_analyze_moods_trend_improving():
    """Moods that improve over time should show 'improving' trend."""
    entries = [
        {"mood": "sad", "date": "2025-01-01"},
        {"mood": "sad", "date": "2025-01-02"},
        {"mood": "happy", "date": "2025-01-03"},
        {"mood": "happy", "date": "2025-01-04"},
        {"mood": "great", "date": "2025-01-05"},
        {"mood": "great", "date": "2025-01-06"},
    ]
    result = analyze_moods(entries)
    assert result["trend"] == "improving"


def test_analyze_moods_trend_declining():
    entries = [
        {"mood": "great", "date": "2025-01-01"},
        {"mood": "great", "date": "2025-01-02"},
        {"mood": "happy", "date": "2025-01-03"},
        {"mood": "happy", "date": "2025-01-04"},
        {"mood": "sad", "date": "2025-01-05"},
        {"mood": "sad", "date": "2025-01-06"},
    ]
    result = analyze_moods(entries)
    assert result["trend"] == "declining"


def test_sentiment_positive():
    text = "Today was wonderful and happy. I feel grateful and joyful."
    result = analyze_sentiment(text)
    assert result["label"] == "positive"
    assert result["positive_count"] >= 3


def test_sentiment_negative():
    text = "I feel sad and anxious. Everything is terrible and overwhelming."
    result = analyze_sentiment(text)
    assert result["label"] == "negative"
    assert result["negative_count"] >= 3


def test_sentiment_neutral():
    text = "I went to the store and bought some groceries."
    result = analyze_sentiment(text)
    assert result["label"] == "neutral"
    assert result["score"] == 0


def test_sentiment_empty():
    result = analyze_sentiment("")
    assert result["label"] == "neutral"
    assert result["score"] == 0


def test_extract_themes():
    entries = [
        {"content": "I love running in the park every morning. Running is my therapy."},
        {"content": "The park is beautiful. I feel love for nature."},
    ]
    themes = extract_themes(entries, top_n=3)
    assert len(themes) > 0
    assert len(themes) <= 3
    words = [t["word"] for t in themes]
    # "running" and "park" should appear
    assert "running" in words or "park" in words or "love" in words


def test_generate_insight_positive():
    entry = {"content": "I feel so happy and grateful today!", "mood": "happy"}
    insight = generate_insight(entry)
    assert len(insight) > 10
    assert isinstance(insight, str)


def test_generate_insight_negative():
    entry = {"content": "Everything feels difficult and sad.", "mood": "sad"}
    insight = generate_insight(entry)
    assert len(insight) > 10


def test_generate_insight_neutral():
    entry = {"content": "I went shopping.", "mood": "neutral"}
    insight = generate_insight(entry)
    assert len(insight) > 10
