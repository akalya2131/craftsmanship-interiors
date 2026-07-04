from __future__ import annotations

import os
import re
import secrets
import sqlite3
from datetime import datetime
from pathlib import Path

from flask import (
    Flask,
    Response,
    flash,
    redirect,
    render_template,
    request,
    session,
    url_for,
)


BASE_DIR = Path(__file__).resolve().parent
DATABASE_DIR = BASE_DIR / "database"
DATABASE_PATH = DATABASE_DIR / "enquiries.db"


app = Flask(__name__)
app.config.update(
    SECRET_KEY=os.environ.get("SECRET_KEY", secrets.token_hex(32)),
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax",
)


SERVICES = [
    {
        "icon": "01",
        "title": "Residential Interiors",
        "summary": "Luxury home interiors planned around comfort, storage, light, and personal taste.",
        "description": "We design premium residences that feel elegant, livable, and deeply personal, from whole-home concepts to individual room transformations.",
        "benefits": ["Personalized layouts", "Premium finishes", "Smart storage", "Long-term durability"],
        "features": ["Space planning", "Furniture design", "Lighting design", "Material selection"],
        "process": ["Consultation", "Concept design", "3D direction", "Execution"],
        "gallery": [
            "https://images.unsplash.com/photo-1600607687920-4e2a09cf159d?auto=format&fit=crop&w=900&q=80",
            "https://images.unsplash.com/photo-1600566753190-17f0baa2a6c3?auto=format&fit=crop&w=900&q=80",
        ],
    },
    {
        "icon": "02",
        "title": "Commercial Interiors",
        "summary": "Sophisticated offices, retail spaces, and business interiors with strong first impressions.",
        "description": "We shape commercial spaces that support productivity, brand perception, client confidence, and efficient day-to-day operations.",
        "benefits": ["Stronger brand presence", "Efficient workflows", "Durable materials", "Better customer experience"],
        "features": ["Reception zones", "Cabins", "Workstations", "Retail displays"],
        "process": ["Site study", "Brand alignment", "Layout planning", "Build coordination"],
        "gallery": [
            "https://images.unsplash.com/photo-1497366754035-f200968a6e72?auto=format&fit=crop&w=900&q=80",
            "https://images.unsplash.com/photo-1497366811353-6870744d04b2?auto=format&fit=crop&w=900&q=80",
        ],
    },
    {
        "icon": "03",
        "title": "Modular Kitchens",
        "summary": "Premium kitchens with efficient workflows, refined finishes, and reliable hardware.",
        "description": "Our kitchen designs balance beauty and utility with intelligent zoning, durable shutters, premium accessories, and easy maintenance.",
        "benefits": ["Ergonomic cooking flow", "Organized storage", "Premium hardware", "Easy upkeep"],
        "features": ["Tall units", "Pull-outs", "Quartz counters", "Task lighting"],
        "process": ["Measurement", "Layout", "Material finalization", "Installation"],
        "gallery": [
            "https://images.unsplash.com/photo-1556912173-3bb406ef7e77?auto=format&fit=crop&w=900&q=80",
            "https://images.unsplash.com/photo-1556909212-d5b604d0c90d?auto=format&fit=crop&w=900&q=80",
        ],
    },
    {
        "icon": "04",
        "title": "Bedroom Designs",
        "summary": "Calm, layered bedroom interiors with wardrobes, lighting, textures, and soft luxury.",
        "description": "We create bedrooms that feel restful and elevated, with a careful balance of comfort, storage, lighting, and material richness.",
        "benefits": ["Better relaxation", "Clutter-free storage", "Layered lighting", "Personalized styling"],
        "features": ["Headboards", "Wardrobes", "Dressing units", "Bedside lighting"],
        "process": ["Lifestyle brief", "Storage planning", "Finish selection", "Styling"],
        "gallery": [
            "https://images.unsplash.com/photo-1615873968403-89e068629265?auto=format&fit=crop&w=900&q=80",
            "https://images.unsplash.com/photo-1560185127-6ed189bf02f4?auto=format&fit=crop&w=900&q=80",
        ],
    },
    {
        "icon": "05",
        "title": "Living Room Designs",
        "summary": "Statement living spaces for entertaining, family life, and everyday elegance.",
        "description": "We design living rooms with strong focal points, refined furniture layouts, premium finishes, and warm lighting.",
        "benefits": ["Elegant hosting", "Balanced layouts", "Premium ambiance", "Functional zoning"],
        "features": ["TV units", "Wall treatments", "Loose furniture", "Accent lighting"],
        "process": ["Use-case mapping", "Moodboard", "Layout", "Final styling"],
        "gallery": [
            "https://images.unsplash.com/photo-1600210491892-03d54c0aaf87?auto=format&fit=crop&w=900&q=80",
            "https://images.unsplash.com/photo-1600607688969-a5bfcd646154?auto=format&fit=crop&w=900&q=80",
        ],
    },
    {
        "icon": "06",
        "title": "Wardrobe Solutions",
        "summary": "Tailored wardrobes designed for premium looks and precise daily organization.",
        "description": "Our wardrobes are designed around your routines, garment types, accessories, and room proportions.",
        "benefits": ["Personalized storage", "Premium shutters", "Better space use", "Clean finishes"],
        "features": ["Sliding wardrobes", "Hinged wardrobes", "Loft storage", "Accessory drawers"],
        "process": ["Inventory mapping", "Measurement", "Internal planning", "Installation"],
        "gallery": [
            "https://images.unsplash.com/photo-1556020685-ae41abfc9365?auto=format&fit=crop&w=900&q=80",
            "https://images.unsplash.com/photo-1616594039964-ae9021a400a0?auto=format&fit=crop&w=900&q=80",
        ],
    },
    {
        "icon": "07",
        "title": "False Ceilings",
        "summary": "Elegant ceiling designs with lighting, depth, and premium architectural detail.",
        "description": "False ceilings bring proportion, lighting control, and a polished architectural finish to living, bedroom, and commercial spaces.",
        "benefits": ["Better lighting", "Cleaner services", "Acoustic comfort", "Premium visual depth"],
        "features": ["Cove lighting", "Gypsum ceilings", "Layered profiles", "Spotlight planning"],
        "process": ["Ceiling survey", "Lighting plan", "Profile design", "Finishing"],
        "gallery": [
            "https://images.unsplash.com/photo-1618220179428-22790b461013?auto=format&fit=crop&w=900&q=80",
            "https://images.unsplash.com/photo-1600607687644-c7171b42498f?auto=format&fit=crop&w=900&q=80",
        ],
    },
    {
        "icon": "08",
        "title": "Renovation Services",
        "summary": "Thoughtful upgrades for existing homes and business spaces without losing character.",
        "description": "We modernize existing interiors with better layouts, fresh finishes, new storage, and a more premium experience.",
        "benefits": ["Fresh identity", "Improved function", "Higher property value", "Coordinated execution"],
        "features": ["Civil updates", "Furniture upgrades", "Lighting refresh", "Material replacement"],
        "process": ["Audit", "Scope planning", "Phased execution", "Handover"],
        "gallery": [
            "https://images.unsplash.com/photo-1600566753086-00f18fb6b3ea?auto=format&fit=crop&w=900&q=80",
            "https://images.unsplash.com/photo-1600121848594-d8644e57abab?auto=format&fit=crop&w=900&q=80",
        ],
    },
]


PORTFOLIO = [
    {
        "name": "Maduravoyal Luxe Residence",
        "location": "Maduravoyal, Chennai",
        "category": "Homes",
        "description": "A warm luxury residence with layered lighting, textured walls, and elegant built-in storage.",
        "image": "https://images.unsplash.com/photo-1600607687939-ce8a6c25118c?auto=format&fit=crop&w=1200&q=80",
    },
    {
        "name": "Contemporary Villa Lounge",
        "location": "ECR, Chennai",
        "category": "Villas",
        "description": "A spacious villa lounge with refined seating, natural light, and premium stone accents.",
        "image": "https://images.unsplash.com/photo-1600566753190-17f0baa2a6c3?auto=format&fit=crop&w=1200&q=80",
    },
    {
        "name": "Statement Kitchen Suite",
        "location": "Anna Nagar, Chennai",
        "category": "Apartments",
        "description": "A modular kitchen designed for efficient cooking, concealed storage, and a polished finish.",
        "image": "https://images.unsplash.com/photo-1556912173-3bb406ef7e77?auto=format&fit=crop&w=1200&q=80",
    },
    {
        "name": "Executive Office Interior",
        "location": "Guindy, Chennai",
        "category": "Commercial",
        "description": "A focused office interior with strong reception impact and practical work zones.",
        "image": "https://images.unsplash.com/photo-1497366754035-f200968a6e72?auto=format&fit=crop&w=1200&q=80",
    },
    {
        "name": "Boutique Bedroom Design",
        "location": "Porur, Chennai",
        "category": "Apartments",
        "description": "A calm bedroom with bespoke wardrobe planning, soft textures, and hotel-like detailing.",
        "image": "https://images.unsplash.com/photo-1615873968403-89e068629265?auto=format&fit=crop&w=1200&q=80",
    },
    {
        "name": "Marble Dining Experience",
        "location": "Adyar, Chennai",
        "category": "Homes",
        "description": "A polished dining area using marble, warm metals, and sculptural lighting.",
        "image": "https://images.unsplash.com/photo-1617103996702-96ff29b1c467?auto=format&fit=crop&w=1200&q=80",
    },
]

WHY_CHOOSE_US = [
    ("Custom Designs", "Every design direction is tailored to your taste, routines, and property."),
    ("Premium Materials", "Curated finishes, hardware, and surfaces selected for beauty and durability."),
    ("Transparent Pricing", "Clear scope, budget conversations, and informed decisions before execution."),
    ("On-Time Delivery", "Practical timelines supported by planned coordination and site follow-up."),
    ("Professional Team", "A disciplined design and execution approach from brief to handover."),
    ("End-to-End Execution", "Concept, sourcing, supervision, and final styling under one process."),
    ("Quality Assurance", "Details are reviewed for fit, finish, alignment, and long-term use."),
    ("Customer Satisfaction", "A client-first experience built around clarity, comfort, and trust."),
]

TESTIMONIALS = [
    {
        "name": "Priya R.",
        "role": "Apartment Owner, Chennai",
        "quote": "The design felt premium without becoming impractical. Every storage detail was thought through beautifully.",
    },
    {
        "name": "Arun S.",
        "role": "Villa Client",
        "quote": "Craftsmanship Interiors brought a calm, luxury look to our home and managed the execution with real care.",
    },
    {
        "name": "Meena K.",
        "role": "Commercial Space Owner",
        "quote": "Our office now feels polished and professional. Clients notice the difference the moment they walk in.",
    },
]

HOME_SERVICES = [
    ("01", "Residential Interiors", "Premium home interiors designed around lifestyle, comfort, storage, and elegance."),
    ("02", "Commercial Interiors", "Professional business spaces that improve brand perception and day-to-day function."),
    ("03", "Modular Kitchens", "Efficient kitchen systems with refined finishes, durable hardware, and smart storage."),
    ("04", "Bedroom Interiors", "Calm, layered bedrooms with wardrobes, lighting, textures, and soft luxury."),
    ("05", "Living Room Interiors", "Statement living spaces planned for family life, hosting, and visual impact."),
    ("06", "False Ceiling Designs", "Elegant ceilings with lighting, depth, and clean architectural detailing."),
    ("07", "Wardrobe Solutions", "Tailored wardrobes that make storage beautiful, accessible, and organized."),
    ("08", "Turnkey Projects", "End-to-end design, sourcing, execution coordination, and handover support."),
]

PAGE_META = {
    "index": {
        "title": "Interior Designers Chennai | Luxury Interior Designers Chennai",
        "description": "Craftsmanship Interiors creates premium residential, commercial, modular kitchen, and turnkey interior design solutions in Chennai.",
        "keywords": "Interior Designers Chennai, Luxury Interior Designers Chennai, Residential Interior Designers Chennai",
    },
    "about": {
        "title": "About Craftsmanship Interiors | Premium Interior Designers Chennai",
        "description": "Meet Craftsmanship Interiors, a founder-led Chennai interior design company specializing in premium residential and commercial interiors.",
        "keywords": "premium interior designers Chennai, luxury interior design company Chennai",
    },
    "services_page": {
        "title": "Interior Design Services Chennai | Modular Kitchen Designers Chennai",
        "description": "Explore residential interiors, commercial interiors, modular kitchens, wardrobes, false ceilings, renovations, and turnkey interior solutions.",
        "keywords": "Modular Kitchen Designers Chennai, Commercial Interior Designers Chennai, Residential Interior Designers Chennai",
    },
    "seo_services": {
        "title": "Luxury Interior Designers Chennai | Modular Kitchen & Commercial Interiors",
        "description": "Craftsmanship Interiors offers luxury residential interiors, commercial interiors, modular kitchens, wardrobes, false ceilings, and turnkey design in Chennai.",
        "keywords": "Interior Designers Chennai, Luxury Interior Designers Chennai, Modular Kitchen Designers Chennai, Commercial Interior Designers Chennai, Residential Interior Designers Chennai",
    },
    "portfolio": {
        "title": "Interior Design Portfolio Chennai | Luxury Homes & Commercial Spaces",
        "description": "View sample luxury interior projects for homes, apartments, villas, kitchens, bedrooms, and commercial spaces in Chennai.",
        "keywords": "luxury interior portfolio Chennai, home interiors Chennai, commercial interiors Chennai",
    },
    "contact": {
        "title": "Contact Interior Designers Chennai | Book Free Consultation",
        "description": "Book a free consultation with Craftsmanship Interiors for luxury residential, commercial, modular kitchen, and turnkey interiors in Chennai.",
        "keywords": "contact interior designers Chennai, interior design consultation Chennai",
    },
    "thankyou": {
        "title": "Thank You | Craftsmanship Interiors Chennai",
        "description": "Thank you for contacting Craftsmanship Interiors. Our team will review your enquiry and respond shortly.",
        "keywords": "Craftsmanship Interiors enquiry",
        "robots": "noindex, follow",
    },
    "admin": {
        "title": "Admin Dashboard | Craftsmanship Interiors",
        "description": "Secure enquiry dashboard for Craftsmanship Interiors.",
        "keywords": "Craftsmanship Interiors admin",
        "robots": "noindex, nofollow",
    },
}

DEFAULT_META = PAGE_META["index"]


def get_connection() -> sqlite3.Connection:
    """Return a SQLite connection with row access by column name."""
    DATABASE_DIR.mkdir(exist_ok=True)
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def init_db() -> None:
    """Create the enquiry table if it does not already exist."""
    with get_connection() as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS enquiries (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                phone TEXT NOT NULL,
                email TEXT,
                service TEXT NOT NULL,
                budget TEXT,
                message TEXT,
                created_at TEXT NOT NULL
            )
            """
        )


def save_enquiry(form_data: dict[str, str]) -> None:
    """Persist a validated customer enquiry."""
    with get_connection() as connection:
        connection.execute(
            """
            INSERT INTO enquiries
                (name, phone, email, service, budget, message, created_at)
            VALUES
                (:name, :phone, :email, :service, :budget, :message, :created_at)
            """,
            {
                **form_data,
                "created_at": datetime.utcnow().isoformat(timespec="seconds"),
            },
        )


def fetch_enquiries(search: str = "", sort: str = "desc") -> list[sqlite3.Row]:
    """Return enquiries with optional search and date sorting."""
    direction = "ASC" if sort == "asc" else "DESC"
    params: list[str] = []
    where = ""
    if search:
        where = """
            WHERE name LIKE ?
               OR phone LIKE ?
               OR email LIKE ?
               OR service LIKE ?
               OR budget LIKE ?
               OR message LIKE ?
        """
        term = f"%{search}%"
        params = [term, term, term, term, term, term]

    with get_connection() as connection:
        return connection.execute(
            f"SELECT * FROM enquiries {where} ORDER BY datetime(created_at) {direction}",
            params,
        ).fetchall()


def delete_enquiry(enquiry_id: int) -> None:
    """Delete one enquiry from the admin dashboard."""
    with get_connection() as connection:
        connection.execute("DELETE FROM enquiries WHERE id = ?", (enquiry_id,))


def validate_enquiry(payload) -> tuple[dict[str, str], list[str]]:
    """Clean and validate public enquiry form fields."""
    fields = {
        "name": payload.get("name", "").strip(),
        "phone": payload.get("phone", "").strip(),
        "email": payload.get("email", "").strip(),
        "service": payload.get("service", "").strip(),
        "budget": payload.get("budget", "").strip(),
        "message": payload.get("message", "").strip(),
    }
    errors: list[str] = []

    if len(fields["name"]) < 2:
        errors.append("Please enter your full name.")
    if not re.fullmatch(r"[0-9+\-\s()]{8,20}", fields["phone"]):
        errors.append("Please enter a valid phone number.")
    if fields["email"] and not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", fields["email"]):
        errors.append("Please enter a valid email address.")
    if not fields["service"]:
        errors.append("Please choose a service.")

    return fields, errors


@app.context_processor
def inject_brand():
    endpoint = request.endpoint or "index"
    meta = PAGE_META.get(endpoint, DEFAULT_META)
    canonical_url = request.base_url
    schema = {
        "@context": "https://schema.org",
        "@type": "InteriorDesignBusiness",
        "name": "Craftsmanship Interiors",
        "founder": "Mary Kalpana",
        "telephone": "+91 9342109049",
        "url": request.url_root.rstrip("/"),
        "address": {
            "@type": "PostalAddress",
            "streetAddress": "1B1K, FA, Jain Naksatra Apartments, Maduravoyal",
            "addressLocality": "Chennai",
            "postalCode": "600095",
            "addressCountry": "IN",
        },
        "areaServed": ["Chennai", "Maduravoyal", "Anna Nagar", "Porur"],
        "priceRange": "Premium",
        "description": meta["description"],
        "sameAs": [
            "https://www.instagram.com/",
            "https://www.facebook.com/",
            "https://www.linkedin.com/",
        ],
        "makesOffer": [
            {"@type": "Offer", "itemOffered": {"@type": "Service", "name": service["title"]}}
            for service in SERVICES
        ],
    }
    return {
        "brand": {
            "name": "Craftsmanship Interiors",
            "founder": "Mary Kalpana",
            "phone": "+91 9342109049",
            "location": "1B1K, FA, Jain Naksatra Apartments, Maduravoyal, Chennai - 600095",
        },
        "services": SERVICES,
        "home_services": HOME_SERVICES,
        "portfolio_categories": ["All", "Homes", "Apartments", "Villas", "Commercial"],
        "meta": meta,
        "canonical_url": canonical_url,
        "schema": schema,
        "whatsapp_url": "https://wa.me/919342109049?text=Hello%20Craftsmanship%20Interiors%2C%0AI%20am%20interested%20in%20your%20interior%20design%20services.",
    }


@app.get("/")
def index():
    return render_template(
        "index.html",
        portfolio=PORTFOLIO,
        testimonials=TESTIMONIALS,
        why_choose_us=WHY_CHOOSE_US,
        page="home",
    )


@app.get("/about")
def about():
    return render_template("about.html", page="about")


@app.get("/services")
def services_page():
    return render_template("services.html", page="services")


@app.get("/interior-designers-chennai")
@app.get("/luxury-interior-designers-chennai")
@app.get("/modular-kitchen-designers-chennai")
@app.get("/commercial-interior-designers-chennai")
@app.get("/residential-interior-designers-chennai")
def seo_services():
    return render_template("services.html", page="services")


@app.get("/robots.txt")
def robots_txt():
    sitemap_url = url_for("sitemap_xml", _external=True)
    return Response(
        f"User-agent: *\nAllow: /\nDisallow: /admin\nDisallow: /logout\nSitemap: {sitemap_url}\n",
        mimetype="text/plain",
    )


@app.get("/sitemap.xml")
def sitemap_xml():
    endpoints = [
        "index",
        "about",
        "services_page",
        "portfolio",
        "contact",
        "seo_services",
    ]
    urls = []
    for endpoint in endpoints:
        if endpoint == "seo_services":
            paths = [
                "interior-designers-chennai",
                "luxury-interior-designers-chennai",
                "modular-kitchen-designers-chennai",
                "commercial-interior-designers-chennai",
                "residential-interior-designers-chennai",
            ]
            urls.extend(f"{request.url_root.rstrip('/')}/{path}" for path in paths)
        else:
            urls.append(url_for(endpoint, _external=True))

    url_nodes = "\n".join(
        f"  <url><loc>{url}</loc><changefreq>weekly</changefreq><priority>0.8</priority></url>"
        for url in urls
    )
    xml = f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{url_nodes}\n</urlset>\n'
    return Response(xml, mimetype="application/xml")


@app.get("/portfolio")
def portfolio():
    return render_template("portfolio.html", portfolio=PORTFOLIO, page="portfolio")


@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        enquiry, errors = validate_enquiry(request.form)
        if errors:
            for error in errors:
                flash(error, "error")
            return render_template("contact.html", form=enquiry, page="contact"), 400

        save_enquiry(enquiry)
        return redirect(url_for("thankyou"))

    return render_template("contact.html", form={}, page="contact")


@app.get("/thank-you")
def thankyou():
    return render_template("thankyou.html", page="thankyou")


@app.route("/admin", methods=["GET", "POST"])
def admin():
    admin_password = os.environ.get("ADMIN_PASSWORD", "craftsmanship-admin")

    if request.method == "POST" and "password" in request.form:
        if request.form.get("password") == admin_password:
            session["admin_authenticated"] = True
            return redirect(url_for("admin"))
        flash("Invalid admin password.", "error")

    if not session.get("admin_authenticated"):
        return render_template("admin.html", enquiries=None, page="admin")

    search = request.args.get("search", "").strip()
    sort = request.args.get("sort", "desc").strip()
    return render_template(
        "admin.html",
        enquiries=fetch_enquiries(search=search, sort=sort),
        search=search,
        sort=sort,
        page="admin",
    )


@app.post("/admin/delete/<int:enquiry_id>")
def admin_delete(enquiry_id: int):
    if not session.get("admin_authenticated"):
        return redirect(url_for("admin"))

    delete_enquiry(enquiry_id)
    flash("Enquiry deleted.", "success")
    return redirect(url_for("admin", search=request.args.get("search", ""), sort=request.args.get("sort", "desc")))


@app.get("/logout")
def logout():
    session.pop("admin_authenticated", None)
    return redirect(url_for("admin"))


@app.errorhandler(404)
def not_found(_error):
    return render_template("404.html", page="404"), 404


init_db()


if __name__ == "__main__":
    app.run(debug=os.environ.get("FLASK_DEBUG") == "1")
