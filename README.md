<div align="center">

# 🌌 UI-VERSE NEXATHON
### *Design. Build. Elevate.*

![Django](https://img.shields.io/badge/Starter-Django-092E20?style=for-the-badge&logo=django&logoColor=white)
![Focus](https://img.shields.io/badge/Focus-UI%2FUX%20Only-6366F1?style=for-the-badge&logo=figma&logoColor=white)
![Submissions](https://img.shields.io/badge/Submit-Public%20GitHub%20Repo-181717?style=for-the-badge&logo=github&logoColor=white)

> Transform a 5-page Django starter structure into a **stunning, modern, and responsive** frontend experience.  
> **Zero backend coding required** — pure creativity, layout craft, and UX execution.

</div>

---

## 🎯 The Challenge

Your mission is simple: **re-imagine and rebuild all 5 starter pages** with a cohesive visual identity, smooth responsiveness, and clean user experience — while keeping the provided Django structure intact so judges can preview every entry uniformly.

| ✨ What Matters | 🚫 What You Don't Need |
| :--- | :--- |
| Modern UI/UX, typography & visual hierarchy | Backend logic, databases, or APIs |
| Responsive layout (Desktop + Mobile) | Modifying `views.py`, `urls.py`, or `settings.py` |
| Clean asset wiring inside `static/` | Heavy frameworks requiring build steps |

---

## 🛠️ Allowed Tools

Use **any external tool** that helps you ship your best design:

* 🎨 **Design & AI Builders:** Figma, Framer, Google Stitch, v0, etc.
* ⚡ **CSS Frameworks (CDN):** Tailwind CSS, Bootstrap, etc.
* 💻 **Core Web Stack:** Custom HTML5, CSS3, and lightweight JavaScript

---

## 📂 Repository Structure & Edit Rules

```text
UI-VERSE NEXATHON/
└── ui_verse_nexathon/
    ├── manage.py                  # 🔒 Locked — Do NOT edit
    ├── db.sqlite3                 # 🔒 Locked — Do NOT edit
    ├── ui_verse_nexathon/
    │   ├── settings.py            # 🔒 Locked — static/ is pre-configured
    │   ├── urls.py                # 🔒 Locked — Do NOT edit
    │   ├── asgi.py                # 🔒 Locked — Do NOT edit
    │   └── wsgi.py                # 🔒 Locked — Do NOT edit
    ├── home/
    │   ├── views.py               # 🔒 Locked — Do NOT edit
    │   ├── models.py              # 🔒 Locked — Do NOT edit
    │   └── templates/             # ✅ EDIT your 5 HTML pages here
    └── static/                    # ✅ PUT CSS, JS, images & assets here
        ├── css/
        ├── js/
        ├── images/
        └── assets/                # Optional: exported builder assets

```

* **✅ Edit / Add Only In:**
* `ui_verse_nexathon/home/templates/` — your 5 redesigned HTML pages
* `ui_verse_nexathon/static/` — stylesheets, scripts, images, icons, fonts, or exported `assets/`
* `screenshots/` *(optional)* — backups of your 5 finished pages
* `README.md` — fill out the **Submission Details** table below


* **🔒 Do Not Edit:**
* Any `.py` backend files or existing template filenames



---

## ⚙️ Technical Guardrails

1. **🔗 Load Local Assets with `{% static %}`**
`static/` is already linked in `settings.py`. Put `{% load static %}` at the top of each HTML page:
```html
{% load static %}
<link rel="stylesheet" href="{% static 'css/style.css' %}">
<img src="{% static 'images/hero.png' %}" alt="Hero">
<script src="{% static 'js/app.js' %}"></script>

```


*(Exported an `assets/` folder from a builder? Drop it inside `ui_verse_nexathon/static/assets/` and load it via `{% static 'assets/filename' %}`.)*

2. **🌐 CDNs Are Welcome** — Tailwind CDN, Bootstrap CDN, Google Fonts, and icon packs work out of the box.

3. **🛡️ Escape `{{ }}` Braces** — If an external tool outputs double curly braces `{{ ... }}` in plain text or JS, wrap that block in `{% verbatim %} ... {% endverbatim %}` to prevent Django template errors.

4. **📦 No Build-Only Folders** — Do not submit raw React/Vite/Next.js `src/` folders requiring `npm run build`. Export plain HTML/CSS/JS.

5. **🧹 Keep Repos Lightweight** — Never push `venv/`, `.venv/`, or `node_modules/`.

---

## 🚀 Preview Locally *(Optional)*

Navigate into the inner `ui_verse_nexathon/` folder (next to `manage.py`) and run:

```bash
cd ui_verse_nexathon
python manage.py runserver

```

Visit **`http://127.0.0.1:8000/`** to inspect all 5 pages in your browser.

> **ℹ️ Note:** `DEBUG = True` is intentionally enabled for local testing and judging. Do not deploy this starter live without setting `DEBUG = False`.

(OR)

## 🚀 Preview Locally *(Optional)*

Open your terminal inside the root `UI-VERSE NEXATHON/` folder and set up a virtual environment (`.venv`):

**1. Create `.venv`**
```bash
python -m venv .venv

```

*(If `python` isn't found on Windows, use `py -m venv .venv`.)*

**2. Activate `.venv`**

* **Windows (PowerShell):**
```powershell
.\.venv\Scripts\Activate.ps1

```


* **Windows (CMD):**
```cmd
.venv\Scripts\activate.bat

```


* **Git Bash / macOS / Linux:**
```bash
source .venv/Scripts/activate
# (Use `source .venv/bin/activate` on macOS / Linux)

```



**3. Install Django & Run the Server**

```bash
pip install django
cd ui_verse_nexathon
python manage.py runserver

```

Visit **`http://127.0.0.1:8000/`** in your browser to inspect all 5 pages.

> **ℹ️ Note:** `DEBUG = True` is intentionally enabled for local testing and judging. Do not deploy this starter live without setting `DEBUG = False`. Also make sure `.venv/` is **never** pushed to GitHub (keep it in `.gitignore`).

```

```
---

## 📩 Formal Submission Guide

> **⏰ Deadline:** `[Date & Time, e.g., Sunday, 6:00 PM IST]`

1. **Create Your Repo:** Click **Use this template** (or **Fork**) on [`UI-VERSE-NEXATHON`](https://github.com/Nandini4372/UI-VERSE-NEXATHON) and set visibility to **Public**.
2. **Push Your Design:** Commit all updated templates, `static/` files, and your filled-out `README.md` before the deadline.
3. **Submit Officially:** Paste your **Public GitHub Repository URL** into the form: **`[Insert Google Form / Tally Link Here]`**

---

## 📋 Participant Submission Details

*(Fill this out in your repository's `README.md` before submitting)*

| Field | Details |
| --- | --- |
| **👤 Participant / Team Name** | `[Your Name / Team Name]` |
| **🎓 College / Affiliation** | `[College Name]` |
| **🛠️ Tools Used** | `[e.g., Figma, Framer, Tailwind CDN, HTML/CSS/JS]` |
| **🌍 Live Preview URL *(Optional)*** | `[Netlify / GitHub Pages / Render link]` |
| **💡 Design Concept / Notes** | `[Brief note on your theme, palette, or UX choices]` |

---

### ✨ Best of luck — build something unforgettable! 🚀

**Tip:** GitHub automatically renders the badges, centered hero header, tables, and blockquotes cleanly as soon as you paste and commit this into `README.md`.
