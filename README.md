```markdown
# UI-VERSE NEXATHON

Welcome to **UI-VERSE NEXATHON**! Your challenge is to transform the provided 5-page Django starter structure into a cohesive, modern, and responsive frontend experience.

You **do not** need to write or maintain any backend logic—this hackathon is judged purely on **UI/UX design, layout quality, responsiveness, and creativity**.

---

## 🛠️ Allowed Tools
You are free to use **any external tool** to design or generate your pages:
- Visual & AI Builders (Figma, Framer, Google Stitch, v0, etc.)
- CSS Frameworks via CDN (Tailwind CSS, Bootstrap, etc.)
- Custom HTML5, CSS3, and lightweight JavaScript

Just make sure your final exported code is placed inside the repository's existing `templates/` and `static/` folders shown below.

---

## 📂 Repository Structure & Edit Rules

Keep the exact folder layout below so the organizing team can wire and preview every submission uniformly:

```text
UI-VERSE NEXATHON/
└── ui_verse_nexathon/
    ├── manage.py                  # ❌ Do NOT edit
    ├── db.sqlite3                 # ❌ Do NOT edit
    ├── ui_verse_nexathon/
    │   ├── settings.py            # ❌ Do NOT edit (static folder is already configured)
    │   ├── urls.py                # ❌ Do NOT edit
    │   ├── asgi.py                # ❌ Do NOT edit
    │   └── wsgi.py                # ❌ Do NOT edit
    ├── home/
    │   ├── views.py               # ❌ Do NOT edit
    │   ├── models.py              # ❌ Do NOT edit
    │   └── templates/             # ✅ EDIT your 5 HTML pages here
    └── static/                    # ✅ PUT your CSS, JS, images, and assets here
        ├── css/
        ├── js/
        ├── images/
        └── assets/                # Optional: drop exported assets here

```

* **✅ EDIT / ADD ONLY IN:**
* `ui_verse_nexathon/home/templates/` (your 5 redesigned HTML pages)
* `ui_verse_nexathon/static/` (CSS, JS, images, icons, fonts, or exported `assets/`)
* `screenshots/` *(optional — add screenshots of your 5 pages as a backup)*
* This `README.md` (fill out the **Submission Details** section at the bottom)


* **❌ DO NOT EDIT:**
* Any `.py` backend files (`manage.py`, `settings.py`, `urls.py`, `views.py`, `models.py`, etc.)
* Existing template filenames (keep the exact 5 filenames provided)



---

## ⚠️ Important Technical Rules

1. **Use Django static tags for local CSS, JS, and images:**
The `static/` folder is already linked in `settings.py`. Put `{% load static %}` at the top of each HTML template and reference files like this:
```html
{% load static %}
<link rel="stylesheet" href="{% static 'css/style.css' %}">
<img src="{% static 'images/hero.png' %}" alt="Hero">
<script src="{% static 'js/app.js' %}"></script>

```


*(If an external builder gives you an `assets/` folder, move it inside `ui_verse_nexathon/static/assets/` and reference it as `{% static 'assets/filename' %}`.)*
2. **CDN links are allowed:** Tailwind CDN, Bootstrap CDN, Google Fonts, and icon libraries work out of the box.
3. **Escape `{{ }}` if needed:** If any external tool outputs double curly braces `{{ ... }}` for plain text or JS, wrap that block inside `{% verbatim %} ... {% endverbatim %}` so Django doesn't throw a template error.
4. **No build-step-only folders:** Do not submit raw React/Vite/Next.js `src/` folders that require `npm run build` to run. Export plain HTML/CSS/JS that Django can serve directly.
5. **No heavy dependencies:** Never push `venv/`, `.venv/`, or `node_modules/` to GitHub.

---

## 🚀 How to Run & Preview Locally (Optional)

Move into the inner `ui_verse_nexathon/` folder (where `manage.py` is located) and run:

```bash
cd ui_verse_nexathon
python manage.py runserver

```

Open `http://127.0.0.1:8000/` in your browser and check all 5 pages.

*(Note: `DEBUG = True` is enabled in this starter repo for easy local testing and judging—do not deploy it to a live public server without turning `DEBUG = False`.)*

---

## 📩 How to Submit (Formal Submission Rules)

* **Deadline:** [Date & Time, e.g., Sunday, 6:00 PM IST]
* **Step 1:** Click **Use this template** (or **Fork**) on `https://github.com/Nandini4372/UI-VERSE-NEXATHON` to create your own **Public** GitHub repository.
* **Step 2:** Push all your redesigned frontend changes to your public repo before the deadline.
* **Step 3:** Submit your **Public GitHub Repository URL** via the official submission form: **[Insert Google Form / Tally Link Here]**

---

### 📋 Participant Submission Details

*(Fill this out in your own repository's README before submitting)*

* **Participant / Team Name:** [Name]
* **College / Affiliation:** [College Name]
* **Tools Used:** [e.g., Figma, Framer, Tailwind CDN, HTML/CSS/JS]
* **Live Preview URL (Optional):** [Netlify / GitHub Pages / Render link]
* **Notes for Judges:** [Any brief note about your design concept or theme]

```

```
