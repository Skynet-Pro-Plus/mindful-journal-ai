# Mindful Journal AI

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](#license)
[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.0+-green.svg)](https://flask.palletsprojects.com/)
[![Status: Beta](https://img.shields.io/badge/Status-Beta-yellow.svg)](#status)

> A Flask web application for mindful journaling with mood tracking, daily writing prompts, gratitude practice, and reflection insights — designed to help you build a consistent writing habit and understand your emotional patterns.

---

## Table of Contents

- [Overview](#overview)
- [Key Features](#key-features)
- [Quick Start](#quick-start)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Tech Stack](#tech-stack)
- [Testing](#testing)
- [Contributing](#contributing)
- [License](#license)

---

## Overview

Mindful Journal AI is a self-hosted journaling application that combines free-form writing with mood tracking, curated daily prompts, and gratitude exercises. Write entries, tag them with your emotional state, and discover patterns in your thoughts over time. All data is stored locally in your browser — no account, no server-side storage.

## Key Features

- **Rich journal editor** — write entries with mood selection and tags
- **Mood tracking dashboard** — visual mood trends over time with emoji indicators
- **Daily writing prompts** — curated mindfulness prompts to spark reflection
- **Gratitude practice** — dedicated section for daily gratitude entries
- **Reflection insights** — sentiment analysis and recurring theme detection
- **Entry history and search** — browse past entries by date, mood, or keyword
- **Local persistence** — entries are saved in your browser via `localStorage`; no account needed
- **Calming, focused UI** — violet/indigo gradient theme designed for mindful writing

## Quick Start

### Prerequisites

- Python 3.8 or higher

### Installation

```bash
git clone https://github.com/Skynet-Pro-Plus/mindful-journal-ai.git
cd mindful-journal-ai
pip install -e ".[dev]"
```

## Usage

```bash
# Option 1: Flask CLI
flask --app mindful_journal_ai.app run

# Option 2: Direct module
python -m mindful_journal_ai.app
```

Open [http://127.0.0.1:5000](http://127.0.0.1:5000) in your browser.

1. Write a journal entry in the editor.
2. Select your mood and add tags.
3. Complete the daily prompt or gratitude section.
4. Browse your mood trends and past entries in the dashboard.

## Project Structure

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

## Tech Stack

- **Backend:** Python, Flask 3.0+
- **Frontend:** HTML/CSS/JS (server-rendered templates, localStorage persistence)
- **Testing:** pytest

## Testing

```bash
pytest
```

## Contributing

1. Fork the repository.
2. Create a feature branch (`git checkout -b feature/your-feature`).
3. Commit your changes (`git commit -m 'Add your feature'`).
4. Push to the branch (`git push origin feature/your-feature`).
5. Open a Pull Request.

## License

This project is licensed under the MIT License.
