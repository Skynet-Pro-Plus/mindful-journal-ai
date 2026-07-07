# 🧘 Mindful Journal AI

A Flask web app for mindful journaling with mood tracking, daily writing prompts, gratitude practice, and reflection insights. Write freely, track emotional well-being, and discover patterns in your thoughts.

## ✨ Features

- **Rich journal editor** — write entries with mood selection and tags
- **Mood tracking dashboard** — visual mood trends over time with emoji indicators
- **Daily writing prompts** — curated mindfulness prompts to spark reflection
- **Gratitude practice** — dedicated section for daily gratitude entries
- **Reflection insights** — sentiment analysis and recurring theme detection
- **Entry history & search** — browse past entries by date, mood, or keyword
- **Beautiful, calming UI** — violet/indigo gradient theme designed for focus
- **localStorage persistence** — your entries stay in your browser, no account needed

## 📦 Installation

```bash
cd mindful-journal-ai
pip install -e ".[dev]"
```

## 🚀 Usage

```bash
flask --app mindful_journal_ai.app run
# or
python -m mindful_journal_ai.app
```

Open http://127.0.0.1:5000 in your browser.

## 🧪 Tests

```bash
pytest
```

## 📁 Structure

```
mindful-journal-ai/
├── mindful_journal_ai/
│   ├── __init__.py
│   ├── app.py              # Flask app & routes
│   ├── prompts.py          # Prompt & insight engine
│   └── templates/
│       └── index.html      # Journal UI
├── tests/
│   └── test_prompts.py
├── pyproject.toml
└── README.md
```

## 📄 License

MIT
