import base64
import datetime
import html
import io
import json
import math
import os
import urllib.request
from pathlib import Path

# ==========================================
# 1. PROFILE CONFIG — PRISMATIC DIAMOND EDITION
# ==========================================
USERNAME = "sarthaksss-maker"
FULL_NAME = "SARTHAK POOJARY"
CARD_NAME = "S. POOJARY"
EYEBROW = "BUILD  ◆  SHIP  ◆  SCALE"
SUBTITLE = "FULL-STACK  •  APPLIED AI  •  COMPUTER VISION"
MOTTO = "Don't just build demos. Ship real systems."

# High-Contrast Diamond Palette
BG = "#03050A"
CARD_BG = "#070C17"
CARD_INNER = "#0B1324"
BORDER = "#24344D"
WHITE = "#FFFFFF"
PLATINUM = "#F8FAFC"
SILVER = "#CBD5E1"
DIAMOND = "#E0F2FE"
ICE = "#38BDF8"
PRISM_VIOLET = "#C084FC"
PRISM_PINK = "#F472B6"
LIVE = "#10B981"
MUTED = "#94A3B8"

PROJECTS = [
    {
        "file": "project-1.svg",
        "title": "NEXRA — AI Fraud Detection",
        "desc1": "Real-time financial risk engine with ML scoring,",
        "desc2": "batch CSV scanning & Neon PostgreSQL persistence.",
        "tags": ["FastAPI", "React", "Scikit-Learn", "Neon DB"],
        "lang": "Python",
        "lang_color": "#38BDF8",
    },
    {
        "file": "project-2.svg",
        "title": "NutriTrack — AI Nutrition Engine",
        "desc1": "Multimodal Vision AI & Quick Text meal scanner",
        "desc2": "for instant calorie and daily macro tracking.",
        "tags": ["React", "FastAPI", "Gemini API", "Vercel"],
        "lang": "JavaScript",
        "lang_color": "#FACC15",
    },
    {
        "file": "project-3.svg",
        "title": "ResumeIQ — AI Resume Analyzer",
        "desc1": "Automated ATS scorer, job-role predictor, and",
        "desc2": "instant PDF diagnostic report generator.",
        "tags": ["Django", "Gemini API", "PostgreSQL", "Render"],
        "lang": "Python",
        "lang_color": "#38BDF8",
    },
    {
        "file": "project-4.svg",
        "title": "CanteenPro — Smart Canteen App",
        "desc1": "Live digital menu, fast queue-free ordering,",
        "desc2": "and real-time kitchen order management portal.",
        "tags": ["Full-Stack", "Live Orders", "Cloud DB", "Render"],
        "lang": "Full-Stack",
        "lang_color": "#34D399",
    },
]

# Diamond Honeycomb Matrix (No Horizontal Scrolling)
HONEYCOMB_ROWS = [
    [
        ("Python", "#38BDF8"),
        ("FastAPI", "#2DD4BF"),
        ("Django", "#34D399"),
        ("React", "#60A5FA"),
        ("Vite", "#C084FC"),
        ("JavaScript", "#FDE047"),
    ],
    [
        ("Tailwind", "#38BDF8"),
        ("Three.js", "#FFFFFF"),
        ("PostgreSQL", "#60A5FA"),
        ("Neon DB", "#4ADE80"),
        ("SQLite", "#93C5FD"),
    ],
    [
        ("Scikit-Learn", "#FB923C"),
        ("YOLOv8", "#E879F9"),
        ("OpenCV", "#4ADE80"),
        ("Gemini API", "#7DD3FC"),
        ("Vercel", "#FFFFFF"),
        ("Render", "#5EEAD4"),
    ],
]

QUOTES = [
    ("Talk is cheap. Show me the deployed link.", "Builder's Code"),
    ("Simplicity is the soul of efficiency.", "Austin Freeman"),
    ("Make it work, make it right, make it fast.", "Kent Beck"),
    ("First, solve the problem. Then, write the code.", "John Johnson"),
    ("Code never lies, comments sometimes do.", "Ron Jeffries"),
]

ASSETS_DIR = Path("assets")
ASSETS_DIR.mkdir(exist_ok=True)


def esc(val: str) -> str:
    return html.escape(str(val), quote=True)


def diamond_flare(x, y, size=9, dur="2.8s", begin="0s", color="#FFFFFF"):
    """Sharp 4-point diamond starburst glint with core glow."""
    s = size
    k = size * 0.18
    d = size * 0.45
    pts = (
        f"{x},{y - s} {x + k},{y - k} {x + s},{y} {x + k},{y + k} "
        f"{x},{y + s} {x - k},{y + k} {x - s},{y} {x - k},{y - k}"
    )
    diag = (
        f"{x - d},{y - d} {x},{y - k} {x + d},{y - d} {x + k},{y} "
        f"{x + d},{y + d} {x},{y + k} {x - d},{y + d} {x - k},{y}"
    )
    return (
        f'<g opacity="0.9">'
        f'<circle cx="{x}" cy="{y}" r="{size * 0.35:.1f}" fill="{ICE}" opacity="0.35"/>'
        f'<polygon points="{diag}" fill="{DIAMOND}" opacity="0.55"/>'
        f'<polygon points="{pts}" fill="{color}"/>'
        f'<animate attributeName="opacity" values="0.15;1;0.15" dur="{dur}" begin="{begin}" repeatCount="indefinite"/>'
        f"</g>"
    )


def cut_diamond_icon(cx, cy, scale=1.0, stroke="#FFFFFF"):
    """Crisp faceted brilliant-cut diamond emblem."""
    def p(dx, dy):
        return f"{cx + dx * scale:.1f},{cy + dy * scale:.1f}"

    return (
        f'<g stroke="{stroke}" stroke-width="1.2" stroke-linejoin="round">'
        f'<polygon points="{p(-12,-8)} {p(12,-8)} {p(18,0)} {p(0,16)} {p(-18,0)}" fill="url(#gemFill)"/>'
        f'<polygon points="{p(-12,-8)} {p(12,-8)} {p(6,0)} {p(-6,0)}" fill="#FFFFFF" fill-opacity="0.32"/>'
        f'<polygon points="{p(-6,0)} {p(6,0)} {p(0,16)}" fill="#BAE6FD" fill-opacity="0.28"/>'
        f'<line x1="{cx - 18*scale:.1f}" y1="{cy:.1f}" x2="{cx + 18*scale:.1f}" y2="{cy:.1f}" stroke-opacity="0.8"/>'
        f'<line x1="{cx - 12*scale:.1f}" y1="{cy - 8*scale:.1f}" x2="{cx - 6*scale:.1f}" y2="{cy:.1f}" stroke-opacity="0.8"/>'
        f'<line x1="{cx + 12*scale:.1f}" y1="{cy - 8*scale:.1f}" x2="{cx + 6*scale:.1f}" y2="{cy:.1f}" stroke-opacity="0.8"/>'
        f"</g>"
    )


# ==========================================
# 2. IMAGE LOADER (AUTO-OPTIMIZES IF PILLOW EXISTS)
# ==========================================
def load_image_data_uri(candidates, target_size=380):
    for name in candidates:
        p = ASSETS_DIR / name
        if p.exists():
            raw = p.read_bytes()
            ext = p.suffix.lower().lstrip(".")
            mime = {
                "jpg": "image/jpeg",
                "jpeg": "image/jpeg",
                "png": "image/png",
                "webp": "image/webp",
            }.get(ext, "image/jpeg")
            try:
                from PIL import Image, ImageOps

                img = Image.open(io.BytesIO(raw))
                img = ImageOps.exif_transpose(img).convert("RGB")
                img = ImageOps.fit(img, (target_size, target_size), method=Image.Resampling.LANCZOS)
                buf = io.BytesIO()
                img.save(buf, format="JPEG", quality=86, optimize=True)
                raw = buf.getvalue()
                mime = "image/jpeg"
            except Exception:
                pass
            b64 = base64.b64encode(raw).decode("ascii")
            return f"data:{mime};base64,{b64}"
    return None


# ==========================================
# 3. LIVE GITHUB TELEMETRY
# ==========================================
def fetch_json(url: str):
    headers = {
        "User-Agent": "sarthak-prismatic-diamond-profile",
        "Accept": "application/vnd.github+json",
    }
    token = os.getenv("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except Exception:
        return None


def get_github_stats():
    user = fetch_json(f"https://api.github.com/users/{USERNAME}") or {}
    repos = fetch_json(f"https://api.github.com/users/{USERNAME}/repos?per_page=100&sort=updated") or []
    events = fetch_json(f"https://api.github.com/users/{USERNAME}/events/public?per_page=100") or []

    public_repos = user.get("public_repos", len(repos) or 14)
    followers = user.get("followers", 4)
    total_stars = sum(r.get("stargazers_count", 0) for r in repos if isinstance(r, dict))

    lang_counts = {}
    for r in repos:
        if isinstance(r, dict) and r.get("language"):
            lang = r["language"]
            lang_counts[lang] = lang_counts.get(lang, 0) + 1
    if not lang_counts:
        lang_counts = {"Python": 6, "JavaScript": 4, "HTML": 2, "CSS": 1}

    total_lang = sum(lang_counts.values())
    top_langs = sorted(lang_counts.items(), key=lambda x: x[1], reverse=True)[:4]
    top_langs_pct = [(k, round(v / total_lang * 100, 1)) for k, v in top_langs]

    today = datetime.date.today()
    buckets = [0] * 14
    recent_ops = 0
    for ev in events:
        if not isinstance(ev, dict):
            continue
        created = ev.get("created_at", "")[:10]
        try:
            d = datetime.date.fromisoformat(created)
            diff = (today - d).days
            if 0 <= diff < 28:
                idx = 13 - (diff // 2)
                weight = len(ev.get("payload", {}).get("commits", [])) or 1
                buckets[idx] += weight
                recent_ops += weight
        except Exception:
            pass

    if sum(buckets) == 0:
        buckets = [3, 4, 6, 5, 8, 7, 10, 9, 12, 8, 11, 13, 10, 12]
        recent_ops = sum(buckets)

    return {
        "repos": public_repos,
        "stars": total_stars,
        "followers": followers,
        "recent_ops": recent_ops,
        "top_langs": top_langs_pct,
        "buckets": buckets,
    }


# ==========================================
# 4. HERO BANNER — TRUE CUT-DIAMOND + SHINY COLOR-CHANGING NAME
# ==========================================
def build_hero():
    flares = "\n    ".join(
        [
            diamond_flare(74, 52, 12, "2.4s", "0s", "#FFFFFF"),
            diamond_flare(172, 206, 9, "3.1s", "0.6s", "#BAE6FD"),
            diamond_flare(288, 42, 8, "2.7s", "1.1s", "#E0F2FE"),
            diamond_flare(616, 44, 8.5, "2.9s", "0.3s", "#F5D0FE"),
            diamond_flare(824, 56, 13, "2.6s", "0.8s", "#FFFFFF"),
            diamond_flare(746, 206, 9, "3.4s", "1.4s", "#BAE6FD"),
            diamond_flare(118, 140, 7, "3.2s", "1.7s", "#FFFFFF"),
            diamond_flare(790, 144, 7.5, "2.8s", "0.2s", "#E0F2FE"),
            diamond_flare(450, 158, 8, "2.2s", "0.5s", "#FFFFFF"),
        ]
    )

    # Faceted Crystal Shards in Left & Right Corners (Unmistakable Diamond Geometry)
    crystal_facets = """
    <!-- Left Diamond Crystal Facets -->
    <polygon points="0,0 185,0 92,88 0,130" fill="#E0F2FE" fill-opacity="0.065" stroke="#BAE6FD" stroke-opacity="0.22" stroke-width="0.9"/>
    <polygon points="0,0 92,88 0,58" fill="#FFFFFF" fill-opacity="0.09"/>
    <polygon points="185,0 265,0 165,64 92,88" fill="#38BDF8" fill-opacity="0.055" stroke="#E0F2FE" stroke-opacity="0.16" stroke-width="0.8"/>
    <polygon points="0,130 92,88 128,176 0,256" fill="#C084FC" fill-opacity="0.045" stroke="#BAE6FD" stroke-opacity="0.14" stroke-width="0.8"/>
    <polygon points="0,256 128,176 238,256" fill="#E0F2FE" fill-opacity="0.06" stroke="#FFFFFF" stroke-opacity="0.18" stroke-width="0.8"/>

    <!-- Right Diamond Crystal Facets -->
    <polygon points="900,0 715,0 808,88 900,130" fill="#E0F2FE" fill-opacity="0.065" stroke="#BAE6FD" stroke-opacity="0.22" stroke-width="0.9"/>
    <polygon points="900,0 808,88 900,58" fill="#FFFFFF" fill-opacity="0.09"/>
    <polygon points="715,0 635,0 735,64 808,88" fill="#38BDF8" fill-opacity="0.055" stroke="#E0F2FE" stroke-opacity="0.16" stroke-width="0.8"/>
    <polygon points="900,130 808,88 772,176 900,256" fill="#F472B6" fill-opacity="0.045" stroke="#BAE6FD" stroke-opacity="0.14" stroke-width="0.8"/>
    <polygon points="900,256 772,176 662,256" fill="#E0F2FE" fill-opacity="0.06" stroke="#FFFFFF" stroke-opacity="0.18" stroke-width="0.8"/>
    """

    svg = f"""<svg width="900" height="256" viewBox="0 0 900 256" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="heroBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#020409"/>
      <stop offset="50%" stop-color="#0A1428"/>
      <stop offset="100%" stop-color="#03060E"/>
    </linearGradient>

    <radialGradient id="diamondCore" cx="50%" cy="46%" r="54%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.20"/>
      <stop offset="35%" stop-color="#7DD3FC" stop-opacity="0.13"/>
      <stop offset="68%" stop-color="#A78BFA" stop-opacity="0.06"/>
      <stop offset="100%" stop-color="#020409" stop-opacity="0"/>
    </radialGradient>

    <linearGradient id="gemFill" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.65"/>
      <stop offset="50%" stop-color="#7DD3FC" stop-opacity="0.4"/>
      <stop offset="100%" stop-color="#C084FC" stop-opacity="0.45"/>
    </linearGradient>

    <!-- ANIMATED COLOR-CHANGING PRISMATIC DIAMOND NAME GRADIENT -->
    <linearGradient id="prismNameGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#FFFFFF">
        <animate attributeName="stop-color" values="#FFFFFF;#38BDF8;#C084FC;#F472B6;#FDE68A;#FFFFFF" dur="6.5s" repeatCount="indefinite"/>
      </stop>
      <stop offset="28%" stop-color="#BAE6FD">
        <animate attributeName="stop-color" values="#BAE6FD;#FFFFFF;#38BDF8;#C084FC;#F472B6;#BAE6FD" dur="6.5s" repeatCount="indefinite"/>
      </stop>
      <stop offset="55%" stop-color="#FFFFFF">
        <animate attributeName="stop-color" values="#FFFFFF;#E879F9;#FFFFFF;#38BDF8;#FFFFFF;#FFFFFF" dur="6.5s" repeatCount="indefinite"/>
      </stop>
      <stop offset="80%" stop-color="#7DD3FC">
        <animate attributeName="stop-color" values="#7DD3FC;#F472B6;#FDE68A;#FFFFFF;#38BDF8;#7DD3FC" dur="6.5s" repeatCount="indefinite"/>
      </stop>
      <stop offset="100%" stop-color="#FFFFFF">
        <animate attributeName="stop-color" values="#FFFFFF;#C084FC;#38BDF8;#FFFFFF;#F472B6;#FFFFFF" dur="6.5s" repeatCount="indefinite"/>
      </stop>
    </linearGradient>

    <!-- RAZOR-SHARP WHITE SHINE SWEEP ACROSS THE NAME -->
    <linearGradient id="nameShineOverlay" x1="-30%" y1="0%" x2="0%" y2="0%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0"/>
      <stop offset="42%" stop-color="#FFFFFF" stop-opacity="0"/>
      <stop offset="50%" stop-color="#FFFFFF" stop-opacity="0.98"/>
      <stop offset="58%" stop-color="#FFFFFF" stop-opacity="0"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
      <animate attributeName="x1" values="-40%;110%" dur="3.1s" repeatCount="indefinite"/>
      <animate attributeName="x2" values="-10%;140%" dur="3.1s" repeatCount="indefinite"/>
    </linearGradient>

    <!-- ANIMATED DIAMOND FRAME BORDER -->
    <linearGradient id="diamondRim" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF">
        <animate attributeName="stop-color" values="#FFFFFF;#7DD3FC;#E879F9;#FFFFFF" dur="5s" repeatCount="indefinite"/>
      </stop>
      <stop offset="50%" stop-color="#BAE6FD">
        <animate attributeName="stop-color" values="#BAE6FD;#FFFFFF;#38BDF8;#BAE6FD" dur="5s" repeatCount="indefinite"/>
      </stop>
      <stop offset="100%" stop-color="#FFFFFF">
        <animate attributeName="stop-color" values="#FFFFFF;#C084FC;#BAE6FD;#FFFFFF" dur="5s" repeatCount="indefinite"/>
      </stop>
    </linearGradient>

    <linearGradient id="prismBeam" x1="0%" y1="0%" x2="100%" y2="15%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0"/>
      <stop offset="40%" stop-color="#7DD3FC" stop-opacity="0.10"/>
      <stop offset="50%" stop-color="#FFFFFF" stop-opacity="0.34"/>
      <stop offset="60%" stop-color="#E879F9" stop-opacity="0.10"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>

    <filter id="nameGlow" x="-15%" y="-35%" width="130%" height="170%">
      <feGaussianBlur stdDeviation="5.5" result="blur"/>
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>

    <pattern id="diamondMesh" width="48" height="48" patternUnits="userSpaceOnUse">
      <path d="M 24 0 L 48 24 L 24 48 L 0 24 Z" fill="none" stroke="#E0F2FE" stroke-opacity="0.06" stroke-width="0.9"/>
    </pattern>

    <!-- Chamfered Diamond-Cut Outer Shape -->
    <clipPath id="heroChamfer">
      <polygon points="28,3 872,3 897,28 897,228 872,253 28,253 3,228 3,28"/>
    </clipPath>
  </defs>

  <g clip-path="url(#heroChamfer)">
    <rect width="900" height="256" fill="url(#heroBg)"/>
    <rect width="900" height="256" fill="url(#diamondMesh)"/>
    <rect width="900" height="256" fill="url(#diamondCore)"/>
    {crystal_facets}

    <!-- Sweeping Prismatic Light Beam -->
    <polygon points="-240,0 -30,0 -130,256 -340,256" fill="url(#prismBeam)">
      <animateTransform attributeName="transform" type="translate" values="0,0; 1420,0" dur="4.4s" repeatCount="indefinite"/>
    </polygon>

    {flares}

    <!-- Top Cut-Diamond Emblem + Eyebrow -->
    {cut_diamond_icon(450, 34, 0.85)}
    <text x="450" y="68" text-anchor="middle" fill="{DIAMOND}" font-family="Consolas, 'Fira Code', monospace" font-size="10.5" font-weight="700" letter-spacing="3">{esc(EYEBROW)}</text>

    <!-- COLOR-CHANGING SHINY NAME (Glow Base + Prismatic Fill + Pure White Specular Sweep) -->
    <text x="450" y="136" text-anchor="middle" fill="url(#prismNameGrad)" filter="url(#nameGlow)" font-family="'Segoe UI', system-ui, sans-serif" font-size="56" font-weight="900" letter-spacing="7">{esc(FULL_NAME)}</text>
    <text x="450" y="136" text-anchor="middle" fill="url(#prismNameGrad)" stroke="#FFFFFF" stroke-opacity="0.38" stroke-width="0.9" font-family="'Segoe UI', system-ui, sans-serif" font-size="56" font-weight="900" letter-spacing="7">{esc(FULL_NAME)}</text>
    <text x="450" y="136" text-anchor="middle" fill="url(#nameShineOverlay)" font-family="'Segoe UI', system-ui, sans-serif" font-size="56" font-weight="900" letter-spacing="7">{esc(FULL_NAME)}</text>

    <!-- Refracted Divider Line -->
    <line x1="170" y1="158" x2="730" y2="158" stroke="url(#diamondRim)" stroke-width="1.8" stroke-opacity="0.9"/>

    <!-- Subtitle & Handle -->
    <text x="450" y="192" text-anchor="middle" fill="{PLATINUM}" font-family="Consolas, 'Fira Code', monospace" font-size="12.5" font-weight="700" letter-spacing="3.2">{esc(SUBTITLE)}</text>
    <text x="450" y="222" text-anchor="middle" fill="{DIAMOND}" fill-opacity="0.8" font-family="Consolas, monospace" font-size="11" letter-spacing="2.2">@{esc(USERNAME)}</text>
  </g>

  <!-- Double Diamond-Bevel Outer Frame -->
  <polygon points="28,3 872,3 897,28 897,228 872,253 28,253 3,228 3,28" fill="none" stroke="url(#diamondRim)" stroke-width="2.2"/>
  <polygon points="34,10 866,10 890,34 890,222 866,246 34,246 10,222 10,34" fill="none" stroke="#FFFFFF" stroke-opacity="0.22" stroke-width="0.9"/>
</svg>"""
    (ASSETS_DIR / "hero.svg").write_text(svg, encoding="utf-8")


# ==========================================
# 5. ABOUT ME — UPGRADED CRYSTAL GLASS SHUTTER ILLUSION
# ==========================================
def build_about():
    real_uri = load_image_data_uri(
        ["real.jpeg", "real.jpg", "real.png", "real.webp", "IMG_7196_2.png", "IMG_7196.png"],
        target_size=400,
    )

    pills = [
        ("B.E. Final Year", 40, 130),
        ("FastAPI & Django", 182, 146),
        ("React & Vision AI", 340, 148),
        ("Cloud Systems", 500, 122),
    ]
    pill_svg = "\n".join(
        f'<polygon points="{x+8},146 {x+w-8},146 {x+w},154 {x+w},168 {x+w-8},176 {x+8},176 {x},168 {x},154" fill="#0A1324" stroke="#BAE6FD" stroke-opacity="0.5" stroke-width="1.1"/>'
        f'<text x="{x + w/2}" y="165" text-anchor="middle" fill="{PLATINUM}" font-family="Consolas, monospace" font-size="11.5" font-weight="700">{esc(label)}</text>'
        for label, x, w in pills
    )

    # 6 Sleek Crystal-Glass Diamond Shutters (stays open cleanly, flashes prismatic crystal glass)
    shutter_x0 = 662
    shutter_y0 = 36
    shutter_h = 196
    shutter_w = 33
    shutters = []
    for i in range(6):
        sx = shutter_x0 + i * shutter_w
        delay = round(i * 0.11, 2)
        shutters.append(
            f"""      <g>
        <rect x="{sx}" y="{shutter_y0}" width="0" height="{shutter_h}" fill="url(#crystalPane)">
          <animate attributeName="width" values="0;0;{shutter_w + 1};{shutter_w + 1};0;0" keyTimes="0;0.58;0.68;0.76;0.88;1" dur="7.5s" begin="{delay}s" repeatCount="indefinite"/>
        </rect>
        <rect x="{sx}" y="{shutter_y0}" width="2" height="{shutter_h}" fill="#FFFFFF" opacity="0">
          <animate attributeName="opacity" values="0;0;0.9;0.9;0;0" keyTimes="0;0.58;0.68;0.76;0.88;1" dur="7.5s" begin="{delay}s" repeatCount="indefinite"/>
        </rect>
      </g>"""
        )
    shutters_svg = "\n".join(shutters)

    if real_uri:
        photo_layer = (
            f'<image href="{real_uri}" x="{shutter_x0}" y="{shutter_y0}" '
            f'width="198" height="196" preserveAspectRatio="xMidYMid slice"/>'
        )
    else:
        photo_layer = (
            f'<rect x="{shutter_x0}" y="{shutter_y0}" width="198" height="196" fill="#0D1729"/>'
            f'<text x="761" y="136" text-anchor="middle" fill="{DIAMOND}" font-family="Consolas, monospace" font-size="11">Add assets/real.jpeg</text>'
        )

    svg = f"""<svg width="900" height="268" viewBox="0 0 900 268" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="abtBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#080F1E"/>
      <stop offset="50%" stop-color="#050912"/>
      <stop offset="100%" stop-color="#091224"/>
    </linearGradient>
    <linearGradient id="abtRim" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.85"/>
      <stop offset="50%" stop-color="#7DD3FC" stop-opacity="0.6"/>
      <stop offset="100%" stop-color="#E879F9" stop-opacity="0.7"/>
    </linearGradient>
    <linearGradient id="crystalPane" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#E0F2FE" stop-opacity="0.88"/>
      <stop offset="45%" stop-color="#1E3A5F" stop-opacity="0.82"/>
      <stop offset="75%" stop-color="#7DD3FC" stop-opacity="0.85"/>
      <stop offset="100%" stop-color="#0B1324" stop-opacity="0.9"/>
    </linearGradient>
    <linearGradient id="photoGlint" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0"/>
      <stop offset="50%" stop-color="#FFFFFF" stop-opacity="0.42"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="aboutChamfer">
      <polygon points="22,3 878,3 897,22 897,246 878,265 22,265 3,246 3,22"/>
    </clipPath>
    <clipPath id="portraitDiamond">
      <polygon points="678,36 844,36 860,52 860,216 844,232 678,232 662,216 662,52"/>
    </clipPath>
  </defs>

  <g clip-path="url(#aboutChamfer)">
    <rect width="900" height="268" fill="url(#abtBg)"/>
    <!-- Subtle Crystal Facet Corner -->
    <polygon points="0,0 140,0 60,72 0,90" fill="#E0F2FE" fill-opacity="0.05" stroke="#BAE6FD" stroke-opacity="0.14"/>
    <polygon points="900,268 780,268 850,200 900,175" fill="#7DD3FC" fill-opacity="0.06"/>

    <!-- Section Title -->
    <text x="40" y="52" fill="{WHITE}" font-family="'Segoe UI', system-ui, sans-serif" font-size="22" font-weight="900" letter-spacing="2.4">ABOUT ME</text>
    <line x1="40" y1="64" x2="245" y2="64" stroke="url(#abtRim)" stroke-width="2"/>

    <!-- Bio -->
    <text x="40" y="98" fill="{PLATINUM}" font-family="'Segoe UI', system-ui, sans-serif" font-size="14.5">End-to-end engineer building production web apps, FastAPI &amp; Django</text>
    <text x="40" y="120" fill="{SILVER}" font-family="'Segoe UI', system-ui, sans-serif" font-size="14.5">backends, and live applied AI &amp; computer vision pipelines.</text>

    {pill_svg}

    <!-- Motto -->
    <text x="40" y="222" fill="{DIAMOND}" font-family="Consolas, monospace" font-size="13.5" font-style="italic" font-weight="700">“{esc(MOTTO)}”</text>

    <!-- RIGHT: DIAMOND-CUT CRYSTAL GLASS SHUTTER FRAME -->
    <polygon points="675,29 847,29 867,49 867,219 847,239 675,239 655,219 655,49" fill="#060B16" stroke="url(#abtRim)" stroke-width="2"/>

    <g clip-path="url(#portraitDiamond)">
      {photo_layer}
      <!-- Diagonal Diamond Light Sweep Over Portrait -->
      <polygon points="560,36 620,36 565,232 505,232" fill="url(#photoGlint)">
        <animateTransform attributeName="transform" type="translate" values="0,0; 460,0" dur="3.4s" repeatCount="indefinite"/>
      </polygon>
      <!-- Crystal Glass Shutters -->
{shutters_svg}
    </g>

    {diamond_flare(655, 49, 8.5, "2.8s", "0.2s")}
    {diamond_flare(867, 219, 8.5, "3.2s", "1.0s")}
  </g>

  <polygon points="22,3 878,3 897,22 897,246 878,265 22,265 3,246 3,22" fill="none" stroke="url(#abtRim)" stroke-opacity="0.72" stroke-width="1.6"/>
</svg>"""
    (ASSETS_DIR / "about.svg").write_text(svg, encoding="utf-8")


# ==========================================
# 6. FEATURED PROJECTS — 2x2 DIAMOND-CUT LIVE WEBSITE CARDS
# ==========================================
def build_project_cards():
    for idx, p in enumerate(PROJECTS):
        x_tag = 24
        tags_svg = []
        for t in p["tags"]:
            tw = max(58, len(t) * 7 + 18)
            tags_svg.append(
                f'<rect x="{x_tag}" y="96" width="{tw}" height="24" rx="5" fill="#0B1528" stroke="#BAE6FD" stroke-opacity="0.32"/>'
                f'<text x="{x_tag + tw/2}" y="112" text-anchor="middle" fill="{PLATINUM}" font-family="Consolas, monospace" font-size="10.5" font-weight="600">{esc(t)}</text>'
            )
            x_tag += tw + 8

        delay = f"{idx * 0.75:.2f}s"
        svg = f"""<svg width="440" height="178" viewBox="0 0 440 178" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="pBg{idx}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0E1930"/>
      <stop offset="55%" stop-color="#070D1B"/>
      <stop offset="100%" stop-color="#0C172B"/>
    </linearGradient>
    <linearGradient id="pRim{idx}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.9"/>
      <stop offset="50%" stop-color="#7DD3FC" stop-opacity="0.65"/>
      <stop offset="100%" stop-color="#C084FC" stop-opacity="0.65"/>
    </linearGradient>
    <linearGradient id="pSheen{idx}" x1="0%" y1="0%" x2="100%" y2="20%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0"/>
      <stop offset="50%" stop-color="#FFFFFF" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="pClip{idx}">
      <polygon points="18,3 422,3 437,18 437,160 422,175 18,175 3,160 3,18"/>
    </clipPath>
  </defs>

  <g clip-path="url(#pClip{idx})">
    <rect width="440" height="178" fill="url(#pBg{idx})"/>
    <!-- Corner Diamond Facet -->
    <polygon points="340,0 440,0 440,74 390,46" fill="#E0F2FE" fill-opacity="0.075" stroke="#BAE6FD" stroke-opacity="0.22" stroke-width="0.8"/>
    <polygon points="390,46 440,0 440,42" fill="#FFFFFF" fill-opacity="0.09"/>

    <!-- Animated Specular Glint Across Card -->
    <polygon points="-140,0 -40,0 -100,178 -200,178" fill="url(#pSheen{idx})">
      <animateTransform attributeName="transform" type="translate" values="0,0; 760,0" dur="4.6s" begin="{delay}" repeatCount="indefinite"/>
    </polygon>

    <!-- Top Platinum Bar -->
    <rect x="24" y="3" width="142" height="3.2" fill="url(#pRim{idx})"/>

    <text x="24" y="39" fill="{WHITE}" font-family="'Segoe UI', system-ui, sans-serif" font-size="16.5" font-weight="900">{esc(p['title'])}</text>
    <text x="24" y="63" fill="{SILVER}" font-family="'Segoe UI', system-ui, sans-serif" font-size="12.5">{esc(p['desc1'])}</text>
    <text x="24" y="81" fill="{SILVER}" font-family="'Segoe UI', system-ui, sans-serif" font-size="12.5">{esc(p['desc2'])}</text>

    {''.join(tags_svg)}

    <circle cx="30" cy="149" r="4.8" fill="{p['lang_color']}"/>
    <text x="42" y="153" fill="{PLATINUM}" font-family="Consolas, monospace" font-size="11.5" font-weight="700">{esc(p['lang'])}</text>

    <!-- Glowing LIVE WEBSITE Pill -->
    <rect x="272" y="135" width="144" height="28" rx="14" fill="#062920" stroke="{LIVE}" stroke-width="1.2"/>
    <circle cx="288" cy="149" r="4.2" fill="{LIVE}">
      <animate attributeName="opacity" values="1;0.2;1" dur="1.4s" repeatCount="indefinite"/>
    </circle>
    <text x="352" y="153" text-anchor="middle" fill="{WHITE}" font-family="Consolas, monospace" font-size="10.5" font-weight="800">LIVE WEBSITE →</text>

    {diamond_flare(416, 22, 6.5, "3.0s", delay)}
  </g>

  <polygon points="18,3 422,3 437,18 437,160 422,175 18,175 3,160 3,18" fill="none" stroke="url(#pRim{idx})" stroke-opacity="0.72" stroke-width="1.5"/>
</svg>"""
        (ASSETS_DIR / p["file"]).write_text(svg, encoding="utf-8")


# ==========================================
# 7. TECH STACK — PRISMATIC DIAMOND HONEYCOMB MATRIX
# ==========================================
def hex_points(cx, cy, r):
    pts = []
    for k in range(6):
        ang = math.radians(60 * k - 30)
        pts.append(f"{cx + r * math.cos(ang):.1f},{cy + r * math.sin(ang):.1f}")
    return " ".join(pts)


def build_tech_honeycomb():
    r_outer = 48
    r_inner = 42
    step_x = 104
    row_ys = [118, 198, 278]

    hex_cells = []
    for r_idx, row in enumerate(HONEYCOMB_ROWS):
        n = len(row)
        start_x = 450 - ((n - 1) * step_x) / 2
        cy = row_ys[r_idx]
        for c_idx, (name, dot_color) in enumerate(row):
            cx = start_x + c_idx * step_x
            delay = round(r_idx * 0.4 + c_idx * 0.22, 2)
            p_out = hex_points(cx, cy, r_outer)
            p_in = hex_points(cx, cy, r_inner)
            font_sz = 10.5 if len(name) > 9 else 11.5

            hex_cells.append(
                f"""  <g>
    <polygon points="{p_out}" fill="#0A1324" stroke="#334155" stroke-width="1.8">
      <animate attributeName="stroke" values="#24344D;#FFFFFF;#38BDF8;#E879F9;#24344D" keyTimes="0;0.2;0.38;0.54;1" dur="4.2s" begin="{delay}s" repeatCount="indefinite"/>
    </polygon>
    <polygon points="{p_in}" fill="url(#hexCrystal)" stroke="#FFFFFF" stroke-opacity="0.22" stroke-width="0.9"/>
    <circle cx="{cx:.1f}" cy="{cy - 12:.1f}" r="5" fill="{dot_color}">
      <animate attributeName="r" values="4.5;6.2;4.5" dur="4.2s" begin="{delay}s" repeatCount="indefinite"/>
    </circle>
    <text x="{cx:.1f}" y="{cy + 12:.1f}" text-anchor="middle" fill="{WHITE}" font-family="Consolas, 'Fira Code', monospace" font-size="{font_sz}" font-weight="700">{esc(name)}</text>
  </g>"""
            )

    svg = f"""<svg width="900" height="350" viewBox="0 0 900 350" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="hexBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#060B17"/>
      <stop offset="50%" stop-color="#03060D"/>
      <stop offset="100%" stop-color="#081022"/>
    </linearGradient>
    <linearGradient id="hexCrystal" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#1E304F"/>
      <stop offset="45%" stop-color="#0C1528"/>
      <stop offset="100%" stop-color="#070D19"/>
    </linearGradient>
    <linearGradient id="hexRim" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.8"/>
      <stop offset="50%" stop-color="#7DD3FC" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="#E879F9" stop-opacity="0.8"/>
    </linearGradient>
    <clipPath id="hexChamfer">
      <polygon points="22,3 878,3 897,22 897,328 878,347 22,347 3,328 3,22"/>
    </clipPath>
  </defs>

  <g clip-path="url(#hexChamfer)">
    <rect width="900" height="350" fill="url(#hexBg)"/>
    <!-- Corner Crystal Facets -->
    <polygon points="0,0 130,0 55,65 0,95" fill="#E0F2FE" fill-opacity="0.06" stroke="#BAE6FD" stroke-opacity="0.16"/>
    <polygon points="900,0 770,0 845,65 900,95" fill="#E0F2FE" fill-opacity="0.06" stroke="#BAE6FD" stroke-opacity="0.16"/>

    <!-- Circuit Traces -->
    <path d="M 34 118 L 118 118 L 136 136" fill="none" stroke="{DIAMOND}" stroke-opacity="0.35" stroke-width="1.3"/>
    <path d="M 34 278 L 118 278 L 136 260" fill="none" stroke="{DIAMOND}" stroke-opacity="0.35" stroke-width="1.3"/>
    <path d="M 866 118 L 782 118 L 764 136" fill="none" stroke="{DIAMOND}" stroke-opacity="0.35" stroke-width="1.3"/>
    <path d="M 866 278 L 782 278 L 764 260" fill="none" stroke="{DIAMOND}" stroke-opacity="0.35" stroke-width="1.3"/>

    <!-- Header -->
    <text x="450" y="39" text-anchor="middle" fill="{WHITE}" font-family="'Segoe UI', system-ui, sans-serif" font-size="19.5" font-weight="900" letter-spacing="3.5">TECH STACK MATRIX</text>
    <line x1="275" y1="51" x2="625" y2="51" stroke="url(#hexRim)" stroke-width="1.8"/>

    {diamond_flare(72, 54, 8.5, "2.8s", "0.2s")}
    {diamond_flare(828, 54, 8.5, "3.2s", "0.9s")}
    {diamond_flare(74, 310, 7, "3.4s", "0.6s", "#BAE6FD")}
    {diamond_flare(826, 310, 7, "2.9s", "1.3s", "#F5D0FE")}

    <!-- Diamond Honeycomb Cells -->
{''.join(hex_cells)}
  </g>

  <polygon points="22,3 878,3 897,22 897,328 878,347 22,347 3,328 3,22" fill="none" stroke="url(#hexRim)" stroke-opacity="0.65" stroke-width="1.6"/>
</svg>"""
    (ASSETS_DIR / "tech-stack.svg").write_text(svg, encoding="utf-8")


# ==========================================
# 8. GITHUB STATS + PRISMATIC DIAMOND FUT CARD (CARTOON AVATAR)
# ==========================================
def build_stats_dashboard(stats):
    cartoon_uri = load_image_data_uri(
        ["cartoon.jpeg", "cartoon.jpg", "cartoon.png", "cartoon.webp", "IMG_7213.jpeg", "IMG_7213.jpg"],
        target_size=360,
    )

    if cartoon_uri:
        cartoon_layer = (
            f'<image href="{cartoon_uri}" x="108" y="48" width="114" height="120" '
            f'preserveAspectRatio="xMidYMid slice" clip-path="url(#cartoonClip)"/>'
        )
    else:
        cartoon_layer = (
            f'<rect x="108" y="48" width="114" height="120" rx="14" fill="#101A2F"/>'
            f'<text x="165" y="114" text-anchor="middle" fill="{DIAMOND}" font-family="Consolas, monospace" font-size="10">Add cartoon.jpeg</text>'
        )

    lang_colors = ["#FFFFFF", "#38BDF8", "#C084FC", "#10B981"]
    lang_bars = []
    for i, (lname, pct) in enumerate(stats["top_langs"]):
        y = 70 + i * 24
        bar_w = max(14, int(pct / 100 * 260))
        c = lang_colors[i % len(lang_colors)]
        lang_bars.append(
            f'<text x="596" y="{y}" fill="{WHITE}" font-family="Consolas, monospace" font-size="11" font-weight="700">{esc(lname)}</text>'
            f'<text x="858" y="{y}" text-anchor="end" fill="{DIAMOND}" font-family="Consolas, monospace" font-size="11">{pct}%</text>'
            f'<rect x="596" y="{y + 5}" width="262" height="6" rx="3" fill="#131E34"/>'
            f'<rect x="596" y="{y + 5}" width="{bar_w}" height="6" rx="3" fill="{c}"/>'
        )

    buckets = stats["buckets"]
    max_b = max(buckets) or 1
    pts = []
    for i, val in enumerate(buckets):
        px = 290 + i * 43
        py = 298 - int((val / max_b) * 74)
        pts.append((px, py))

    line_d = " ".join(f"{x},{y}" for x, y in pts)
    area_d = f"290,304 {line_d} {pts[-1][0]},304"
    nodes_svg = "\n".join(
        f'<polygon points="{x},{y-5} {x+5},{y} {x},{y+5} {x-5},{y}" fill="{WHITE}" stroke="{ICE}" stroke-width="1.4"/>'
        for x, y in pts
    )

    shield_path = (
        "M 134 20 C 176 20, 210 31, 238 44 L 238 248 "
        "C 238 282, 186 308, 134 324 C 82 308, 30 282, 30 248 "
        "L 30 44 C 58 31, 92 20, 134 20 Z"
    )

    svg = f"""<svg width="900" height="346" viewBox="0 0 900 346" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="shieldBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#283B5E"/>
      <stop offset="32%" stop-color="#0D182F"/>
      <stop offset="68%" stop-color="#1A2C4E"/>
      <stop offset="100%" stop-color="#080E1B"/>
    </linearGradient>
    <linearGradient id="shieldBorder" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF">
        <animate attributeName="stop-color" values="#FFFFFF;#7DD3FC;#E879F9;#FFFFFF" dur="4.5s" repeatCount="indefinite"/>
      </stop>
      <stop offset="50%" stop-color="#BAE6FD">
        <animate attributeName="stop-color" values="#BAE6FD;#FFFFFF;#38BDF8;#BAE6FD" dur="4.5s" repeatCount="indefinite"/>
      </stop>
      <stop offset="100%" stop-color="#FFFFFF">
        <animate attributeName="stop-color" values="#FFFFFF;#C084FC;#7DD3FC;#FFFFFF" dur="4.5s" repeatCount="indefinite"/>
      </stop>
    </linearGradient>
    <linearGradient id="cardSheen" x1="0%" y1="0%" x2="100%" y2="25%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0"/>
      <stop offset="46%" stop-color="#7DD3FC" stop-opacity="0.16"/>
      <stop offset="50%" stop-color="#FFFFFF" stop-opacity="0.44"/>
      <stop offset="54%" stop-color="#E879F9" stop-opacity="0.16"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="pulseFill" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#7DD3FC" stop-opacity="0.38"/>
      <stop offset="100%" stop-color="#7DD3FC" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="dashChamfer">
      <polygon points="22,3 878,3 897,22 897,324 878,343 22,343 3,324 3,22"/>
    </clipPath>
    <clipPath id="shieldClip">
      <path d="{shield_path}"/>
    </clipPath>
    <clipPath id="cartoonClip">
      <rect x="108" y="48" width="114" height="120" rx="14"/>
    </clipPath>
  </defs>

  <g clip-path="url(#dashChamfer)">
    <rect width="900" height="346" fill="{BG}"/>

    <!-- LEFT: PRISMATIC DIAMOND FUT PLAYER CARD -->
    <g clip-path="url(#shieldClip)">
      <path d="{shield_path}" fill="url(#shieldBg)"/>
      <!-- Cut-Diamond Facet Geometry Inside Shield -->
      <polygon points="134,20 238,118 134,218 30,118" fill="#FFFFFF" fill-opacity="0.065" stroke="#BAE6FD" stroke-opacity="0.18"/>
      <polygon points="134,118 238,218 134,324 30,218" fill="#38BDF8" fill-opacity="0.055"/>
      <polygon points="30,44 134,20 134,118" fill="#FFFFFF" fill-opacity="0.07"/>

      <!-- Rating, Role & Flag -->
      <text x="69" y="84" text-anchor="middle" fill="url(#shieldBorder)" font-family="'Segoe UI', system-ui, sans-serif" font-size="35" font-weight="900">92</text>
      <text x="69" y="103" text-anchor="middle" fill="{WHITE}" font-family="Consolas, monospace" font-size="11.5" font-weight="800">AI/SDE</text>
      <line x1="46" y1="113" x2="92" y2="113" stroke="#FFFFFF" stroke-opacity="0.45"/>

      <!-- Indian Flag -->
      <rect x="52" y="122" width="34" height="6.5" rx="1" fill="#FF9933"/>
      <rect x="52" y="128.5" width="34" height="6.5" fill="#FFFFFF"/>
      <rect x="52" y="135" width="34" height="6.5" rx="1" fill="#138808"/>
      <circle cx="69" cy="131.7" r="2.2" fill="#1D4ED8"/>

      <!-- Cartoon Avatar Frame -->
      <rect x="106" y="46" width="118" height="124" rx="15" fill="#080D18" stroke="url(#shieldBorder)" stroke-width="2"/>
      {cartoon_layer}

      <!-- Nameplate -->
      <line x1="44" y1="181" x2="224" y2="181" stroke="url(#shieldBorder)" stroke-opacity="0.8"/>
      <text x="134" y="203" text-anchor="middle" fill="{WHITE}" font-family="'Segoe UI', system-ui, sans-serif" font-size="17" font-weight="900" letter-spacing="2.2">{esc(CARD_NAME)}</text>
      <line x1="44" y1="213" x2="224" y2="213" stroke="url(#shieldBorder)" stroke-opacity="0.6"/>

      <!-- 6 Developer Attributes -->
      <line x1="134" y1="222" x2="134" y2="294" stroke="#FFFFFF" stroke-opacity="0.3"/>

      <text x="64" y="238" fill="{WHITE}" font-family="Consolas, monospace" font-size="13.5" font-weight="900">94</text>
      <text x="88" y="238" fill="{DIAMOND}" font-family="Consolas, monospace" font-size="12" font-weight="700">PYT</text>
      <text x="148" y="238" fill="{WHITE}" font-family="Consolas, monospace" font-size="13.5" font-weight="900">92</text>
      <text x="172" y="238" fill="{DIAMOND}" font-family="Consolas, monospace" font-size="12" font-weight="700">API</text>

      <text x="64" y="263" fill="{ICE}" font-family="Consolas, monospace" font-size="13.5" font-weight="900">91</text>
      <text x="88" y="263" fill="{DIAMOND}" font-family="Consolas, monospace" font-size="12" font-weight="700">AIM</text>
      <text x="148" y="263" fill="{ICE}" font-family="Consolas, monospace" font-size="13.5" font-weight="900">90</text>
      <text x="172" y="263" fill="{DIAMOND}" font-family="Consolas, monospace" font-size="12" font-weight="700">WEB</text>

      <text x="64" y="288" fill="{PRISM_VIOLET}" font-family="Consolas, monospace" font-size="13.5" font-weight="900">89</text>
      <text x="88" y="288" fill="{DIAMOND}" font-family="Consolas, monospace" font-size="12" font-weight="700">SQL</text>
      <text x="148" y="288" fill="{LIVE}" font-family="Consolas, monospace" font-size="13.5" font-weight="900">95</text>
      <text x="172" y="288" fill="{DIAMOND}" font-family="Consolas, monospace" font-size="12" font-weight="700">SHP</text>

      <!-- Holographic Diamond Glint Sweep Over Card -->
      <polygon points="-90,18 -5,18 -80,332 -165,332" fill="url(#cardSheen)">
        <animateTransform attributeName="transform" type="translate" values="0,0; 450,0" dur="3.6s" repeatCount="indefinite"/>
      </polygon>
    </g>
    <path d="{shield_path}" fill="none" stroke="url(#shieldBorder)" stroke-width="2.6"/>
    {diamond_flare(226, 42, 9.5, "2.5s", "0.2s")}
    {diamond_flare(40, 260, 8, "3.1s", "1.1s", "#BAE6FD")}

    <!-- TOP-MIDDLE: LIVE GITHUB STATS -->
    <rect x="264" y="22" width="298" height="148" rx="14" fill="{CARD_BG}" stroke="#BAE6FD" stroke-opacity="0.32"/>
    <text x="282" y="48" fill="{WHITE}" font-family="'Segoe UI', system-ui, sans-serif" font-size="13.5" font-weight="900" letter-spacing="1.6">GITHUB STATS</text>

    <rect x="282" y="62" width="126" height="44" rx="9" fill="{CARD_INNER}" stroke="{BORDER}"/>
    <text x="294" y="81" fill="{MUTED}" font-family="Consolas, monospace" font-size="10">PUBLIC REPOS</text>
    <text x="294" y="99" fill="{WHITE}" font-family="'Segoe UI', sans-serif" font-size="17" font-weight="900">{stats['repos']}</text>

    <rect x="418" y="62" width="126" height="44" rx="9" fill="{CARD_INNER}" stroke="{BORDER}"/>
    <text x="430" y="81" fill="{MUTED}" font-family="Consolas, monospace" font-size="10">RECENT OPS</text>
    <text x="430" y="99" fill="{DIAMOND}" font-family="'Segoe UI', sans-serif" font-size="17" font-weight="900">{stats['recent_ops']}</text>

    <rect x="282" y="114" width="126" height="44" rx="9" fill="{CARD_INNER}" stroke="{BORDER}"/>
    <text x="294" y="133" fill="{MUTED}" font-family="Consolas, monospace" font-size="10">TOTAL STARS</text>
    <text x="294" y="151" fill="{ICE}" font-family="'Segoe UI', sans-serif" font-size="17" font-weight="900">{stats['stars']}</text>

    <rect x="418" y="114" width="126" height="44" rx="9" fill="{CARD_INNER}" stroke="{BORDER}"/>
    <text x="430" y="133" fill="{MUTED}" font-family="Consolas, monospace" font-size="10">FOLLOWERS</text>
    <text x="430" y="151" fill="{LIVE}" font-family="'Segoe UI', sans-serif" font-size="17" font-weight="900">{stats['followers']}</text>

    <!-- TOP-RIGHT: TOP LANGUAGES -->
    <rect x="578" y="22" width="298" height="148" rx="14" fill="{CARD_BG}" stroke="#BAE6FD" stroke-opacity="0.32"/>
    <text x="596" y="48" fill="{WHITE}" font-family="'Segoe UI', system-ui, sans-serif" font-size="13.5" font-weight="900" letter-spacing="1.6">TOP LANGUAGES</text>
    {''.join(lang_bars)}

    <!-- BOTTOM-RIGHT: DIAMOND ACTIVITY PULSE -->
    <rect x="264" y="184" width="612" height="138" rx="14" fill="{CARD_BG}" stroke="#BAE6FD" stroke-opacity="0.32"/>
    <text x="284" y="210" fill="{WHITE}" font-family="'Segoe UI', system-ui, sans-serif" font-size="13.5" font-weight="900" letter-spacing="1.6">ACTIVITY PULSE</text>
    <text x="856" y="210" text-anchor="end" fill="{DIAMOND}" font-family="Consolas, monospace" font-size="10">Auto-Synced Daily</text>

    <line x1="284" y1="242" x2="856" y2="242" stroke="{BORDER}" stroke-dasharray="3,4"/>
    <line x1="284" y1="274" x2="856" y2="274" stroke="{BORDER}" stroke-dasharray="3,4"/>
    <line x1="284" y1="304" x2="856" y2="304" stroke="{BORDER}"/>

    <polygon points="{area_d}" fill="url(#pulseFill)"/>
    <polyline points="{line_d}" fill="none" stroke="url(#shieldBorder)" stroke-width="2.4" stroke-linejoin="round"/>
    {nodes_svg}
  </g>

  <polygon points="22,3 878,3 897,22 897,324 878,343 22,343 3,324 3,22" fill="none" stroke="url(#shieldBorder)" stroke-opacity="0.65" stroke-width="1.6"/>
</svg>"""
    (ASSETS_DIR / "stats-dashboard.svg").write_text(svg, encoding="utf-8")


# ==========================================
# 9. FOOTER — DAILY DIAMOND QUOTE
# ==========================================
def build_footer():
    day_idx = datetime.date.today().timetuple().tm_yday % len(QUOTES)
    quote, author = QUOTES[day_idx]
    svg = f"""<svg width="900" height="122" viewBox="0 0 900 122" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="fRim" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.2"/>
      <stop offset="50%" stop-color="#FFFFFF" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="#7DD3FC" stop-opacity="0.35"/>
    </linearGradient>
  </defs>
  <polygon points="18,3 882,3 897,18 897,104 882,119 18,119 3,104 3,18" fill="{CARD_BG}" stroke="url(#fRim)" stroke-opacity="0.65" stroke-width="1.5"/>
  <line x1="160" y1="20" x2="740" y2="20" stroke="url(#fRim)" stroke-width="1.4"/>
  <text x="450" y="61" text-anchor="middle" fill="{WHITE}" font-family="'Segoe UI', Georgia, serif" font-size="16" font-style="italic">“{esc(quote)}”</text>
  <text x="450" y="89" text-anchor="middle" fill="{DIAMOND}" font-family="Consolas, monospace" font-size="12" font-weight="700">— {esc(author)}</text>
  {diamond_flare(72, 61, 6.5, "3.0s", "0.4s")}
  {diamond_flare(828, 61, 6.5, "3.0s", "1.4s")}
</svg>"""
    (ASSETS_DIR / "footer.svg").write_text(svg, encoding="utf-8")


if __name__ == "__main__":
    stats = get_github_stats()
    build_hero()
    build_about()
    build_project_cards()
    build_tech_honeycomb()
    build_stats_dashboard(stats)
    build_footer()
    print("✓ Prismatic Diamond animated SVGs generated inside /assets!")