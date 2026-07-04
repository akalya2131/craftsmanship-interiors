# Craftsmanship Interiors

Premium multi-page Flask website for **Craftsmanship Interiors**, a luxury interior design and turnkey interior solutions company in Chennai founded by **Mary Kalpana**.

## Features

- Multi-page Flask website with reusable Jinja templates.
- Mobile-first luxury black and gold UI.
- Responsive navigation, glassmorphism cards, scroll reveal effects, and premium portfolio layouts.
- Full home page with hero, about preview, services, why choose us, animated statistics, portfolio preview, testimonials, and CTA.
- About page with story, mission, vision, values, founder message, timeline, and team section.
- Detailed services page with benefits, features, process, and gallery blocks.
- Portfolio filtering and lightbox previews.
- Contact page with validated enquiry form, Google Maps embed, business hours, and FAQ.
- Floating WhatsApp integration with pre-filled enquiry message.
- Sticky contact, consultation, and call-now conversion actions.
- Lead capture popup for free consultation enquiries.
- Trust-building home sections for design process, workflow, testimonials, project gallery, and before/after showcase.
- Page-level SEO metadata, Open Graph tags, Twitter tags, JSON-LD schema, `robots.txt`, and `sitemap.xml`.
- SEO-friendly landing routes for Chennai interior design keywords.
- Minified production assets served from `static/css/style.min.css` and `static/js/script.min.js`.
- SEO metadata for Chennai interior design searches.
- Customer enquiry form with validation.
- SQLite enquiry database at `database/enquiries.db`.
- Password-protected admin dashboard at `/admin` with search, date sorting, and delete actions.
- Clean MVC-style organization with route, validation, persistence, template, and asset separation.

## Project Structure

```text
craftsmanship-interiors/
├── app.py
├── requirements.txt
├── database/
│   └── enquiries.db
├── static/
│   ├── css/
│   │   └── style.css
│   ├── js/
│   │   └── script.js
│   └── images/
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── about.html
│   ├── services.html
│   ├── portfolio.html
│   ├── contact.html
│   ├── thankyou.html
│   ├── admin.html
│   └── 404.html
└── README.md
```

## Local Setup

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Open `http://127.0.0.1:5000`.

## Admin Dashboard

The admin dashboard is available at:

```text
/admin
```

Default local password:

```text
craftsmanship-admin
```

For production, set a strong password:

```bash
set ADMIN_PASSWORD=your-secure-password
set SECRET_KEY=your-long-random-secret
```

## Production Notes

- Use a production WSGI server such as Gunicorn behind Nginx or a managed Python host.
- Set `SECRET_KEY` and `ADMIN_PASSWORD` as environment variables.
- Keep the SQLite database backed up, or migrate enquiries to a managed database if traffic grows.
- Replace the curated remote portfolio imagery with original project photography when available.
- Configure analytics, Google Search Console, and a proper domain-level sitemap before launch.

## Business Details

- **Company:** Craftsmanship Interiors
- **Founder:** Mary Kalpana
- **Phone:** +91 9342109049
- **Location:** 1B1K, FA, Jain Naksatra Apartments, Maduravoyal, Chennai - 600095
- **Industry:** Interior Design & Turnkey Interior Solutions
