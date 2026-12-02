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
# 1. PROFILE CONFIG — DIAMOND SHINY EDITION
# ==========================================
USERNAME = "sarthaksss-maker"
FULL_NAME = "SARTHAK POOJARY"
CARD_NAME = "S. POOJARY"
EYEBROW = "BUILD  •  SHIP  •  SCALE"
SUBTITLE = "FULL-STACK  •  APPLIED AI  •  COMPUTER VISION"
MOTTO = "Don't just build demos. Ship real systems."

# Diamond Shiny Palette
BG = "#05070D"
CARD_BG = "#0A0F1A"
CARD_INNER = "#0E1525"
BORDER = "#1E293B"
PLATINUM = "#F8FAFC"
SILVER = "#CBD5E1"
DIAMOND = "#BAE6FD"
ICE = "#38BDF8"
LIVE = "#10B981"
MUTED = "#94A3B8"

PROJECTS = [
    {
        "file": "project-1.svg",
        "title": "NEXRA — AI Fraud Detection",
        "desc1": "Real-time financial risk engine with ML scoring,",
        "desc2": "batch CSV scanning & Neon PostgreSQL persistence.",
        "tags": ["FastAPI", "React", "Scikit-Learn", "Neon DB"],
        "badge": "LIVE APP",
        "is_live": True,
        "lang": "Python",
        "lang_color": "#38BDF8",
    },
    {
        "file": "project-2.svg",
        "title": "NutriTrack — AI Nutrition Engine",
        "desc1": "Multimodal Vision AI & Quick Text meal scanner",
        "desc2": "for instant calorie and daily macro tracking.",
        "tags": ["React", "FastAPI", "Gemini API", "Render"],
        "badge": "LIVE APP",
        "is_live": True,
        "lang": "JavaScript",
        "lang_color": "#FACC15",
    },
    {
        "file": "project-3.svg",
        "title": "AI Resume Analyzer",
        "desc1": "Automated ATS scorer, job-role predictor, and",
        "desc2": "downloadable PDF diagnostic report generator.",
        "tags": ["Django", "Gemini API", "PostgreSQL", "ReportLab"],
        "badge": "FULL-STACK AI",
        "is_live": False,
        "lang": "Python",
        "lang_color": "#38BDF8",
    },
    {
        "file": "project-4.svg",
        "title": "Warehouse Damage Detection",
        "desc1": "Conveyor-belt computer vision pipeline detecting",
        "desc2": "and classifying damaged packages from video feeds.",
        "tags": ["YOLOv8", "OpenCV", "FastAPI", "React"],
        "badge": "COMPUTER VISION",
        "is_live": False,
        "lang": "Python",
        "lang_color": "#38BDF8",
    },
]

# ONLY skills from your actual projects — rendered as a Diamond Honeycomb Matrix
HONEYCOMB_ROWS = [
    [
        ("Python", "#38BDF8"),
        ("FastAPI", "#2DD4BF"),
        ("Django", "#34D399"),
        ("React", "#60A5FA"),
        ("Vite", "#A78BFA"),
        ("JavaScript", "#FDE047"),
    ],
    [
        ("Tailwind", "#38BDF8"),
        ("Three.js", "#F8FAFC"),
        ("PostgreSQL", "#60A5FA"),
        ("Neon DB", "#4ADE80"),
        ("SQLite", "#93C5FD"),
    ],
    [
        ("Scikit-Learn", "#FB923C"),
        ("YOLOv8", "#C084FC"),
        ("OpenCV", "#4ADE80"),
        ("Gemini API", "#7DD3FC"),
        ("Vercel", "#F8FAFC"),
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


def diamond_star(x, y, size=6, dur="3.4s", begin="0s", color="#E0F2FE"):
    s = size
    k = size * 0.28
    pts = (
        f"{x},{y - s} {x + k},{y - k} {x + s},{y} {x + k},{y + k} "
        f"{x},{y + s} {x - k},{y + k} {x - s},{y} {x - k},{y - k}"
    )
    return (
        f'<polygon points="{pts}" fill="{color}" opacity="0.85">'
        f'<animate attributeName="opacity" values="0.15;1;0.15" dur="{dur}" begin="{begin}" repeatCount="indefinite"/>'
        f"</polygon>"
    )


# ==========================================
# 2. IMAGE LOADER (AUTO-OPTIMIZES IF PILLOW EXISTS)
# ==========================================
def load_image_data_uri(candidates, target_size=360):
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
            }.get(ext, "image/png")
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
# 3. LIVE GITHUB TELEMETRY (ZERO EXTERNAL DEPS)
# ==========================================
def fetch_json(url: str):
    headers = {
        "User-Agent": "sarthak-diamond-profile",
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

    public_repos = user.get("public_repos", len(repos) or 8)
    followers = user.get("followers", 0)
    total_stars = sum(r.get("stargazers_count", 0) for r in repos if isinstance(r, dict))

    lang_counts = {}
    for r in repos:
        if isinstance(r, dict) and r.get("language"):
            lang = r["language"]
            lang_counts[lang] = lang_counts.get(lang, 0) + 1
    if not lang_counts:
        lang_counts = {"Python": 5, "JavaScript": 3, "HTML": 2, "CSS": 1}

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
        buckets = [2, 3, 5, 4, 7, 6, 9, 8, 11, 7, 10, 12, 9, 11]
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
# 4. HERO BANNER — DIAMOND SHINY METALLIC
# ==========================================
def build_hero():
    stars = "\n    ".join(
        [
            diamond_star(88, 56, 7, "2.8s", "0s"),
            diamond_star(195, 198, 5, "3.6s", "0.7s", "#BAE6FD"),
            diamond_star(280, 44, 4.5, "3.1s", "1.2s"),
            diamond_star(635, 48, 5.5, "2.9s", "0.4s", "#BAE6FD"),
            diamond_star(804, 62, 7.5, "3.3s", "0.9s"),
            diamond_star(760, 196, 5, "3.8s", "1.5s"),
            diamond_star(128, 132, 4, "4.0s", "1.8s", "#7DD3FC"),
            diamond_star(840, 140, 4.5, "3.2s", "0.3s", "#7DD3FC"),
        ]
    )

    svg = f"""<svg width="900" height="252" viewBox="0 0 900 252" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="heroBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#03050A"/>
      <stop offset="50%" stop-color="#0B1324"/>
      <stop offset="100%" stop-color="#04070E"/>
    </linearGradient>
    <radialGradient id="diamondSpot" cx="50%" cy="32%" r="60%">
      <stop offset="0%" stop-color="#E0F2FE" stop-opacity="0.22"/>
      <stop offset="45%" stop-color="#38BDF8" stop-opacity="0.09"/>
      <stop offset="100%" stop-color="{BG}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="diamondMetal" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#94A3B8"/>
      <stop offset="25%" stop-color="#F8FAFC"/>
      <stop offset="50%" stop-color="#BAE6FD"/>
      <stop offset="75%" stop-color="#FFFFFF"/>
      <stop offset="100%" stop-color="#94A3B8"/>
    </linearGradient>
    <linearGradient id="prismSweep" x1="0%" y1="0%" x2="100%" y2="20%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0"/>
      <stop offset="45%" stop-color="#E0F2FE" stop-opacity="0.06"/>
      <stop offset="50%" stop-color="#FFFFFF" stop-opacity="0.24"/>
      <stop offset="55%" stop-color="#BAE6FD" stop-opacity="0.06"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>
    <pattern id="facetGrid" width="44" height="44" patternUnits="userSpaceOnUse">
      <path d="M 22 0 L 44 22 L 22 44 L 0 22 Z" fill="none" stroke="#E0F2FE" stroke-opacity="0.045" stroke-width="1"/>
    </pattern>
    <clipPath id="heroClip">
      <rect x="2" y="2" width="896" height="248" rx="18"/>
    </clipPath>
  </defs>

  <g clip-path="url(#heroClip)">
    <rect width="900" height="252" fill="url(#heroBg)"/>
    <rect width="900" height="252" fill="url(#facetGrid)"/>
    <rect width="900" height="252" fill="url(#diamondSpot)"/>

    <!-- Diagonal Diamond Light Sweep -->
    <polygon points="-240,0 -40,0 -120,252 -320,252" fill="url(#prismSweep)">
      <animateTransform attributeName="transform" type="translate" values="0,0; 1380,0" dur="5.2s" repeatCount="indefinite"/>
    </polygon>

    {stars}

    <!-- Diamond Corner Brackets -->
    <path d="M 22 46 L 22 22 L 46 22" fill="none" stroke="{DIAMOND}" stroke-width="2" stroke-opacity="0.85"/>
    <path d="M 854 22 L 878 22 L 878 46" fill="none" stroke="{DIAMOND}" stroke-width="2" stroke-opacity="0.85"/>
    <path d="M 22 206 L 22 230 L 46 230" fill="none" stroke="{SILVER}" stroke-width="2" stroke-opacity="0.7"/>
    <path d="M 854 230 L 878 230 L 878 206" fill="none" stroke="{SILVER}" stroke-width="2" stroke-opacity="0.7"/>

    <!-- Top Eyebrow -->
    <rect x="336" y="34" width="228" height="24" rx="12" fill="#0A1120" stroke="{DIAMOND}" stroke-opacity="0.45"/>
    <text x="450" y="50" text-anchor="middle" fill="{DIAMOND}" font-family="Consolas, 'Fira Code', monospace" font-size="10.5" font-weight="700" letter-spacing="2.4">{esc(EYEBROW)}</text>

    <!-- Main Diamond Chrome Name -->
    <text x="450" y="132" text-anchor="middle" fill="url(#diamondMetal)" font-family="'Segoe UI', system-ui, sans-serif" font-size="54" font-weight="900" letter-spacing="7">{esc(FULL_NAME)}</text>

    <!-- Diamond Center Flare Line -->
    <line x1="210" y1="154" x2="690" y2="154" stroke="url(#diamondMetal)" stroke-width="1.8" stroke-opacity="0.7"/>
    <polygon points="450,148 456,154 450,160 444,154" fill="{PLATINUM}"/>

    <!-- Subtitle -->
    <text x="450" y="188" text-anchor="middle" fill="{SILVER}" font-family="Consolas, 'Fira Code', monospace" font-size="12.5" font-weight="700" letter-spacing="3">{esc(SUBTITLE)}</text>

    <!-- Username Signature -->
    <text x="450" y="218" text-anchor="middle" fill="{MUTED}" font-family="Consolas, monospace" font-size="11" letter-spacing="2">@{esc(USERNAME)}</text>
  </g>

  <rect x="2" y="2" width="896" height="248" rx="18" fill="none" stroke="url(#diamondMetal)" stroke-opacity="0.45" stroke-width="1.5"/>
</svg>"""
    (ASSETS_DIR / "hero.svg").write_text(svg, encoding="utf-8")


# ==========================================
# 5. ABOUT ME — GLASS SHUTTER ILLUSION (REAL PHOTO)
# ==========================================
def build_about():
    real_uri = load_image_data_uri(
        ["real.png", "real.jpg", "real.jpeg", "real.webp", "IMG_7196_2.png", "IMG_7196.png"],
        target_size=400,
    )

    pills = [
        ("B.E. Final Year", 40, 130),
        ("FastAPI & Django", 182, 146),
        ("React & Vision AI", 340, 148),
        ("Cloud Systems", 500, 122),
    ]
    pill_svg = "\n".join(
        f'<rect x="{x}" y="146" width="{w}" height="30" rx="8" fill="#0B1220" stroke="{DIAMOND}" stroke-opacity="0.4"/>'
        f'<text x="{x + w/2}" y="165" text-anchor="middle" fill="{PLATINUM}" font-family="Consolas, monospace" font-size="11.5" font-weight="600">{esc(label)}</text>'
        for label, x, w in pills
    )

    # 6 Vertical Frosted Diamond-Glass Shutters covering x=664..856 (each 32px wide)
    shutter_x0 = 664
    shutter_y0 = 38
    shutter_h = 192
    shutter_w = 32
    shutters = []
    for i in range(6):
        sx = shutter_x0 + i * shutter_w
        delay = round(i * 0.13, 2)
        shutters.append(
            f"""      <g>
        <rect x="{sx}" y="{shutter_y0}" width="{shutter_w + 1}" height="{shutter_h}" fill="url(#frostedGlass)">
          <animate attributeName="width" values="{shutter_w + 1};{shutter_w + 1};0;0;{shutter_w + 1};{shutter_w + 1}" keyTimes="0;0.14;0.28;0.74;0.88;1" dur="7.2s" begin="{delay}s" repeatCount="indefinite"/>
        </rect>
        <rect x="{sx}" y="{shutter_y0}" width="1.6" height="{shutter_h}" fill="#E0F2FE" opacity="0.55">
          <animate attributeName="opacity" values="0.6;0.6;0;0;0.6;0.6" keyTimes="0;0.14;0.27;0.75;0.88;1" dur="7.2s" begin="{delay}s" repeatCount="indefinite"/>
        </rect>
      </g>"""
        )
    shutters_svg = "\n".join(shutters)

    if real_uri:
        photo_layer = (
            f'<image href="{real_uri}" x="{shutter_x0}" y="{shutter_y0}" '
            f'width="192" height="192" preserveAspectRatio="xMidYMid slice"/>'
        )
    else:
        photo_layer = (
            f'<rect x="{shutter_x0}" y="{shutter_y0}" width="192" height="192" fill="#0D1729"/>'
            f'<text x="760" y="130" text-anchor="middle" fill="{DIAMOND}" font-family="Consolas, monospace" font-size="11">Add assets/real.png</text>'
            f'<text x="760" y="148" text-anchor="middle" fill="{MUTED}" font-family="Consolas, monospace" font-size="10">&amp; re-run script</text>'
        )

    svg = f"""<svg width="900" height="268" viewBox="0 0 900 268" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="abtBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#090E1A"/>
      <stop offset="100%" stop-color="{BG}"/>
    </linearGradient>
    <linearGradient id="dLine" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0"/>
      <stop offset="50%" stop-color="{DIAMOND}" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="frostedGlass" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#1E293B" stop-opacity="0.96"/>
      <stop offset="45%" stop-color="#0F172A" stop-opacity="0.94"/>
      <stop offset="75%" stop-color="#334155" stop-opacity="0.92"/>
      <stop offset="100%" stop-color="#0B1120" stop-opacity="0.97"/>
    </linearGradient>
    <linearGradient id="glassGlint" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0"/>
      <stop offset="50%" stop-color="#E0F2FE" stop-opacity="0.32"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="portraitClip">
      <rect x="{shutter_x0}" y="{shutter_y0}" width="192" height="192" rx="14"/>
    </clipPath>
  </defs>

  <rect x="2" y="2" width="896" height="264" rx="18" fill="url(#abtBg)" stroke="{BORDER}" stroke-width="1.5"/>

  <!-- Section Heading -->
  <text x="40" y="50" fill="{PLATINUM}" font-family="'Segoe UI', system-ui, sans-serif" font-size="21" font-weight="900" letter-spacing="2">ABOUT ME</text>
  <line x1="40" y1="62" x2="230" y2="62" stroke="url(#dLine)" stroke-width="2"/>

  <!-- Bio -->
  <text x="40" y="96" fill="{SILVER}" font-family="'Segoe UI', system-ui, sans-serif" font-size="14.5">End-to-end engineer building production web apps, FastAPI &amp; Django</text>
  <text x="40" y="118" fill="{SILVER}" font-family="'Segoe UI', system-ui, sans-serif" font-size="14.5">backends, and live applied AI &amp; computer vision pipelines.</text>

  {pill_svg}

  <!-- Motto -->
  <text x="40" y="220" fill="{DIAMOND}" font-family="Consolas, monospace" font-size="13" font-style="italic" font-weight="700">“{esc(MOTTO)}”</text>

  <!-- RIGHT: GLASS SHUTTER ILLUSION FRAME -->
  <rect x="658" y="32" width="204" height="204" rx="18" fill="#060B14" stroke="{DIAMOND}" stroke-opacity="0.55" stroke-width="1.5"/>
  <path d="M 652 54 L 652 26 L 680 26" fill="none" stroke="{PLATINUM}" stroke-width="2" stroke-opacity="0.8"/>
  <path d="M 840 242 L 868 242 L 868 214" fill="none" stroke="{PLATINUM}" stroke-width="2" stroke-opacity="0.8"/>

  <g clip-path="url(#portraitClip)">
    {photo_layer}
    <!-- Diagonal Diamond Sheen Across Real Photo -->
    <polygon points="560,38 615,38 565,230 510,230" fill="url(#glassGlint)">
      <animateTransform attributeName="transform" type="translate" values="0,0; 440,0" dur="3.6s" repeatCount="indefinite"/>
    </polygon>
    <!-- 6 Staggered Frosted Glass Shutters -->
{shutters_svg}
  </g>

  {diamond_star(652, 26, 5, "3.1s", "0.2s")}
  {diamond_star(868, 242, 5, "3.5s", "1.1s")}
</svg>"""
    (ASSETS_DIR / "about.svg").write_text(svg, encoding="utf-8")


# ==========================================
# 6. FEATURED PROJECTS (CLICKABLE 2x2 DIAMOND CARDS)
# ==========================================
def build_project_cards():
    for idx, p in enumerate(PROJECTS):
        x_tag = 24
        tags_svg = []
        for t in p["tags"]:
            tw = max(58, len(t) * 7 + 18)
            tags_svg.append(
                f'<rect x="{x_tag}" y="96" width="{tw}" height="24" rx="6" fill="#0B1324" stroke="{BORDER}"/>'
                f'<text x="{x_tag + tw/2}" y="112" text-anchor="middle" fill="{SILVER}" font-family="Consolas, monospace" font-size="10.5" font-weight="600">{esc(t)}</text>'
            )
            x_tag += tw + 8

        badge_color = LIVE if p["is_live"] else DIAMOND
        badge_bg = "#06231B" if p["is_live"] else "#0D1B2E"
        bx = 304 if p["is_live"] else 280
        bw = 112 if p["is_live"] else 136
        dot = (
            f'<circle cx="{bx + 15}" cy="147" r="4" fill="{LIVE}">'
            f'<animate attributeName="opacity" values="1;0.2;1" dur="1.5s" repeatCount="indefinite"/>'
            f"</circle>"
            if p["is_live"]
            else f'<polygon points="{bx+14},143 {bx+18},147 {bx+14},151 {bx+10},147" fill="{DIAMOND}"/>'
        )

        svg = f"""<svg width="440" height="176" viewBox="0 0 440 176" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="pBg{idx}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0E1525"/>
      <stop offset="100%" stop-color="#060912"/>
    </linearGradient>
    <linearGradient id="pMetal{idx}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#94A3B8"/>
      <stop offset="50%" stop-color="#F8FAFC"/>
      <stop offset="100%" stop-color="#38BDF8"/>
    </linearGradient>
  </defs>

  <rect x="2" y="2" width="436" height="172" rx="16" fill="url(#pBg{idx})" stroke="{DIAMOND}" stroke-opacity="0.32" stroke-width="1.3"/>
  <rect x="24" y="2" width="136" height="3" rx="1.5" fill="url(#pMetal{idx})"/>

  <text x="24" y="38" fill="{PLATINUM}" font-family="'Segoe UI', system-ui, sans-serif" font-size="16.5" font-weight="800">{esc(p['title'])}</text>
  <text x="24" y="62" fill="{MUTED}" font-family="'Segoe UI', system-ui, sans-serif" font-size="12.5">{esc(p['desc1'])}</text>
  <text x="24" y="80" fill="{MUTED}" font-family="'Segoe UI', system-ui, sans-serif" font-size="12.5">{esc(p['desc2'])}</text>

  {''.join(tags_svg)}

  <circle cx="30" cy="147" r="4.8" fill="{p['lang_color']}"/>
  <text x="42" y="151" fill="{SILVER}" font-family="Consolas, monospace" font-size="11.5" font-weight="600">{esc(p['lang'])}</text>

  <rect x="{bx}" y="133" width="{bw}" height="28" rx="14" fill="{badge_bg}" stroke="{badge_color}" stroke-opacity="0.7"/>
  {dot}
  <text x="{bx + bw/2 + 6}" y="151" text-anchor="middle" fill="{PLATINUM}" font-family="Consolas, monospace" font-size="10.5" font-weight="700">{esc(p['badge'])} →</text>
</svg>"""
        (ASSETS_DIR / p["file"]).write_text(svg, encoding="utf-8")


# ==========================================
# 7. TECH STACK — ANIMATED DIAMOND HONEYCOMB MATRIX
#    (ZERO HORIZONTAL SCROLLING!)
# ==========================================
def hex_points(cx, cy, r):
    pts = []
    for k in range(6):
        ang = math.radians(60 * k - 30)  # pointy-top hexagon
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
            delay = round(r_idx * 0.45 + c_idx * 0.25, 2)
            p_out = hex_points(cx, cy, r_outer)
            p_in = hex_points(cx, cy, r_inner)
            font_sz = 10.5 if len(name) > 9 else 11.5

            hex_cells.append(
                f"""  <g>
    <polygon points="{p_out}" fill="#09101E" stroke="#334155" stroke-width="1.6">
      <animate attributeName="stroke" values="#1E293B;#E0F2FE;#38BDF8;#1E293B" keyTimes="0;0.22;0.42;1" dur="4.2s" begin="{delay}s" repeatCount="indefinite"/>
    </polygon>
    <polygon points="{p_in}" fill="url(#hexFill)" stroke="#E0F2FE" stroke-opacity="0.12" stroke-width="1"/>
    <circle cx="{cx:.1f}" cy="{cy - 12:.1f}" r="5" fill="{dot_color}">
      <animate attributeName="r" values="4.5;6;4.5" dur="4.2s" begin="{delay}s" repeatCount="indefinite"/>
    </circle>
    <text x="{cx:.1f}" y="{cy + 12:.1f}" text-anchor="middle" fill="{PLATINUM}" font-family="Consolas, 'Fira Code', monospace" font-size="{font_sz}" font-weight="700">{esc(name)}</text>
  </g>"""
            )

    svg = f"""<svg width="900" height="348" viewBox="0 0 900 348" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="hexBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#070B14"/>
      <stop offset="100%" stop-color="#04060B"/>
    </linearGradient>
    <linearGradient id="hexFill" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#131E34"/>
      <stop offset="50%" stop-color="#0B1222"/>
      <stop offset="100%" stop-color="#070C17"/>
    </linearGradient>
    <linearGradient id="hexLine" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0"/>
      <stop offset="50%" stop-color="{DIAMOND}" stop-opacity="0.9"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>
  </defs>

  <rect x="2" y="2" width="896" height="344" rx="18" fill="url(#hexBg)" stroke="{BORDER}" stroke-width="1.5"/>

  <!-- Subtle Side Circuit Traces -->
  <path d="M 32 118 L 118 118 L 136 136" fill="none" stroke="{DIAMOND}" stroke-opacity="0.22" stroke-width="1.2"/>
  <path d="M 32 278 L 118 278 L 136 260" fill="none" stroke="{DIAMOND}" stroke-opacity="0.22" stroke-width="1.2"/>
  <path d="M 868 118 L 782 118 L 764 136" fill="none" stroke="{DIAMOND}" stroke-opacity="0.22" stroke-width="1.2"/>
  <path d="M 868 278 L 782 278 L 764 260" fill="none" stroke="{DIAMOND}" stroke-opacity="0.22" stroke-width="1.2"/>
  <circle cx="32" cy="118" r="3" fill="{DIAMOND}" opacity="0.6"/>
  <circle cx="32" cy="278" r="3" fill="{DIAMOND}" opacity="0.6"/>
  <circle cx="868" cy="118" r="3" fill="{DIAMOND}" opacity="0.6"/>
  <circle cx="868" cy="278" r="3" fill="{DIAMOND}" opacity="0.6"/>

  <!-- Header -->
  <text x="450" y="38" text-anchor="middle" fill="{PLATINUM}" font-family="'Segoe UI', system-ui, sans-serif" font-size="19" font-weight="900" letter-spacing="3">TECH STACK MATRIX</text>
  <line x1="290" y1="50" x2="610" y2="50" stroke="url(#hexLine)" stroke-width="1.6"/>

  {diamond_star(76, 60, 5, "3.2s", "0.2s")}
  {diamond_star(824, 60, 5, "3.6s", "1.0s")}
  {diamond_star(84, 312, 4.5, "3.9s", "0.8s", "#BAE6FD")}
  {diamond_star(816, 312, 4.5, "3.0s", "1.5s", "#BAE6FD")}

  <!-- Diamond Honeycomb Cells -->
{''.join(hex_cells)}
</svg>"""
    (ASSETS_DIR / "tech-stack.svg").write_text(svg, encoding="utf-8")


# ==========================================
# 8. GITHUB STATS + DIAMOND FUT PLAYER CARD (CARTOON AVATAR)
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
            f'<text x="165" y="106" text-anchor="middle" fill="{DIAMOND}" font-family="Consolas, monospace" font-size="10">Add assets/</text>'
            f'<text x="165" y="122" text-anchor="middle" fill="{DIAMOND}" font-family="Consolas, monospace" font-size="10">cartoon.jpeg</text>'
        )

    # Top Language Bars
    lang_colors = ["#F8FAFC", "#38BDF8", "#94A3B8", "#10B981"]
    lang_bars = []
    for i, (lname, pct) in enumerate(stats["top_langs"]):
        y = 70 + i * 24
        bar_w = max(14, int(pct / 100 * 260))
        c = lang_colors[i % len(lang_colors)]
        lang_bars.append(
            f'<text x="596" y="{y}" fill="{PLATINUM}" font-family="Consolas, monospace" font-size="11">{esc(lname)}</text>'
            f'<text x="858" y="{y}" text-anchor="end" fill="{MUTED}" font-family="Consolas, monospace" font-size="11">{pct}%</text>'
            f'<rect x="596" y="{y + 5}" width="262" height="6" rx="3" fill="#131C30"/>'
            f'<rect x="596" y="{y + 5}" width="{bar_w}" height="6" rx="3" fill="{c}"/>'
        )

    # Activity Pulse Graph (14 buckets spanning x=290..850)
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
        f'<polygon points="{x},{y-4.5} {x+4.5},{y} {x},{y+4.5} {x-4.5},{y}" fill="{PLATINUM}" stroke="{ICE}" stroke-width="1.3"/>'
        for x, y in pts
    )

    shield_path = (
        "M 134 22 C 176 22, 210 33, 238 46 L 238 248 "
        "C 238 282, 186 306, 134 322 C 82 306, 30 282, 30 248 "
        "L 30 46 C 58 33, 92 22, 134 22 Z"
    )

    svg = f"""<svg width="900" height="344" viewBox="0 0 900 344" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="shieldBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#1E293B"/>
      <stop offset="35%" stop-color="#0B1325"/>
      <stop offset="70%" stop-color="#162238"/>
      <stop offset="100%" stop-color="#070B14"/>
    </linearGradient>
    <linearGradient id="shieldBorder" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF"/>
      <stop offset="35%" stop-color="#BAE6FD"/>
      <stop offset="70%" stop-color="#94A3B8"/>
      <stop offset="100%" stop-color="#E0F2FE"/>
    </linearGradient>
    <linearGradient id="cardSheen" x1="0%" y1="0%" x2="100%" y2="25%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0"/>
      <stop offset="50%" stop-color="#FFFFFF" stop-opacity="0.24"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="pulseFill" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{DIAMOND}" stop-opacity="0.34"/>
      <stop offset="100%" stop-color="{DIAMOND}" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="shieldClip">
      <path d="{shield_path}"/>
    </clipPath>
    <clipPath id="cartoonClip">
      <rect x="108" y="48" width="114" height="120" rx="14"/>
    </clipPath>
  </defs>

  <rect x="2" y="2" width="896" height="340" rx="18" fill="{BG}" stroke="{BORDER}" stroke-width="1.5"/>

  <!-- LEFT: DIAMOND FUT PLAYER CARD WITH CARTOON AVATAR -->
  <g clip-path="url(#shieldClip)">
    <path d="{shield_path}" fill="url(#shieldBg)"/>
    <!-- Subtle Diamond Facet Lines Inside Card -->
    <polygon points="134,22 238,120 134,220 30,120" fill="#E0F2FE" fill-opacity="0.04"/>
    <polygon points="134,120 238,220 134,322 30,220" fill="#38BDF8" fill-opacity="0.03"/>

    <!-- Rating, Position & Indian Flag -->
    <text x="69" y="84" text-anchor="middle" fill="url(#shieldBorder)" font-family="'Segoe UI', system-ui, sans-serif" font-size="34" font-weight="900">92</text>
    <text x="69" y="103" text-anchor="middle" fill="{DIAMOND}" font-family="Consolas, monospace" font-size="11.5" font-weight="800">AI/SDE</text>
    <line x1="48" y1="113" x2="90" y2="113" stroke="{DIAMOND}" stroke-opacity="0.4"/>

    <!-- Mini Indian Flag -->
    <rect x="52" y="122" width="34" height="6.5" rx="1" fill="#FF9933"/>
    <rect x="52" y="128.5" width="34" height="6.5" fill="#FFFFFF"/>
    <rect x="52" y="135" width="34" height="6.5" rx="1" fill="#138808"/>
    <circle cx="69" cy="131.7" r="2.2" fill="#1D4ED8"/>

    <!-- Cartoon Portrait Frame Inside Card -->
    <rect x="106" y="46" width="118" height="124" rx="15" fill="#080D18" stroke="url(#shieldBorder)" stroke-width="1.6"/>
    {cartoon_layer}

    <!-- Nameplate -->
    <line x1="46" y1="181" x2="222" y2="181" stroke="url(#shieldBorder)" stroke-opacity="0.55"/>
    <text x="134" y="203" text-anchor="middle" fill="{PLATINUM}" font-family="'Segoe UI', system-ui, sans-serif" font-size="17" font-weight="900" letter-spacing="2">{esc(CARD_NAME)}</text>
    <line x1="46" y1="213" x2="222" y2="213" stroke="url(#shieldBorder)" stroke-opacity="0.4"/>

    <!-- 6 FUT-Style Developer Attributes -->
    <line x1="134" y1="222" x2="134" y2="294" stroke="{DIAMOND}" stroke-opacity="0.28"/>

    <text x="64" y="238" fill="{PLATINUM}" font-family="Consolas, monospace" font-size="13.5" font-weight="900">94</text>
    <text x="88" y="238" fill="{MUTED}" font-family="Consolas, monospace" font-size="12" font-weight="700">PYT</text>
    <text x="148" y="238" fill="{PLATINUM}" font-family="Consolas, monospace" font-size="13.5" font-weight="900">92</text>
    <text x="172" y="238" fill="{MUTED}" font-family="Consolas, monospace" font-size="12" font-weight="700">API</text>

    <text x="64" y="263" fill="{DIAMOND}" font-family="Consolas, monospace" font-size="13.5" font-weight="900">91</text>
    <text x="88" y="263" fill="{MUTED}" font-family="Consolas, monospace" font-size="12" font-weight="700">AIM</text>
    <text x="148" y="263" fill="{DIAMOND}" font-family="Consolas, monospace" font-size="13.5" font-weight="900">90</text>
    <text x="172" y="263" fill="{MUTED}" font-family="Consolas, monospace" font-size="12" font-weight="700">WEB</text>

    <text x="64" y="288" fill="{ICE}" font-family="Consolas, monospace" font-size="13.5" font-weight="900">89</text>
    <text x="88" y="288" fill="{MUTED}" font-family="Consolas, monospace" font-size="12" font-weight="700">SQL</text>
    <text x="148" y="288" fill="{LIVE}" font-family="Consolas, monospace" font-size="13.5" font-weight="900">95</text>
    <text x="172" y="288" fill="{MUTED}" font-family="Consolas, monospace" font-size="12" font-weight="700">SHP</text>

    <!-- Animated Holographic Diamond Sheen Over Card -->
    <polygon points="-90,20 -10,20 -80,330 -160,330" fill="url(#cardSheen)">
      <animateTransform attributeName="transform" type="translate" values="0,0; 440,0" dur="4.2s" repeatCount="indefinite"/>
    </polygon>
  </g>
  <path d="{shield_path}" fill="none" stroke="url(#shieldBorder)" stroke-width="2.2"/>
  {diamond_star(224, 42, 6, "2.8s", "0.3s")}
  {diamond_star(42, 260, 5, "3.4s", "1.2s", "#BAE6FD")}

  <!-- TOP-MIDDLE: LIVE GITHUB STATS -->
  <rect x="264" y="22" width="298" height="148" rx="16" fill="{CARD_BG}" stroke="{BORDER}"/>
  <text x="282" y="48" fill="{PLATINUM}" font-family="'Segoe UI', system-ui, sans-serif" font-size="13.5" font-weight="800" letter-spacing="1.4">GITHUB STATS</text>

  <rect x="282" y="62" width="126" height="44" rx="10" fill="{CARD_INNER}" stroke="{BORDER}"/>
  <text x="294" y="81" fill="{MUTED}" font-family="Consolas, monospace" font-size="10">PUBLIC REPOS</text>
  <text x="294" y="99" fill="{PLATINUM}" font-family="'Segoe UI', sans-serif" font-size="17" font-weight="900">{stats['repos']}</text>

  <rect x="418" y="62" width="126" height="44" rx="10" fill="{CARD_INNER}" stroke="{BORDER}"/>
  <text x="430" y="81" fill="{MUTED}" font-family="Consolas, monospace" font-size="10">RECENT OPS</text>
  <text x="430" y="99" fill="{DIAMOND}" font-family="'Segoe UI', sans-serif" font-size="17" font-weight="900">{stats['recent_ops']}</text>

  <rect x="282" y="114" width="126" height="44" rx="10" fill="{CARD_INNER}" stroke="{BORDER}"/>
  <text x="294" y="133" fill="{MUTED}" font-family="Consolas, monospace" font-size="10">TOTAL STARS</text>
  <text x="294" y="151" fill="{ICE}" font-family="'Segoe UI', sans-serif" font-size="17" font-weight="900">{stats['stars']}</text>

  <rect x="418" y="114" width="126" height="44" rx="10" fill="{CARD_INNER}" stroke="{BORDER}"/>
  <text x="430" y="133" fill="{MUTED}" font-family="Consolas, monospace" font-size="10">FOLLOWERS</text>
  <text x="430" y="151" fill="{LIVE}" font-family="'Segoe UI', sans-serif" font-size="17" font-weight="900">{stats['followers']}</text>

  <!-- TOP-RIGHT: TOP LANGUAGES -->
  <rect x="578" y="22" width="298" height="148" rx="16" fill="{CARD_BG}" stroke="{BORDER}"/>
  <text x="596" y="48" fill="{PLATINUM}" font-family="'Segoe UI', system-ui, sans-serif" font-size="13.5" font-weight="800" letter-spacing="1.4">TOP LANGUAGES</text>
  {''.join(lang_bars)}

  <!-- BOTTOM-RIGHT: DIAMOND ACTIVITY PULSE -->
  <rect x="264" y="184" width="612" height="138" rx="16" fill="{CARD_BG}" stroke="{BORDER}"/>
  <text x="284" y="210" fill="{PLATINUM}" font-family="'Segoe UI', system-ui, sans-serif" font-size="13.5" font-weight="800" letter-spacing="1.4">ACTIVITY PULSE</text>
  <text x="856" y="210" text-anchor="end" fill="{MUTED}" font-family="Consolas, monospace" font-size="10">Live via GitHub Actions</text>

  <line x1="284" y1="242" x2="856" y2="242" stroke="{BORDER}" stroke-dasharray="3,4"/>
  <line x1="284" y1="274" x2="856" y2="274" stroke="{BORDER}" stroke-dasharray="3,4"/>
  <line x1="284" y1="304" x2="856" y2="304" stroke="{BORDER}"/>

  <polygon points="{area_d}" fill="url(#pulseFill)"/>
  <polyline points="{line_d}" fill="none" stroke="url(#shieldBorder)" stroke-width="2.2" stroke-linejoin="round"/>
  {nodes_svg}
</svg>"""
    (ASSETS_DIR / "stats-dashboard.svg").write_text(svg, encoding="utf-8")


# ==========================================
# 9. FOOTER — DAILY DIAMOND QUOTE
# ==========================================
def build_footer():
    day_idx = datetime.date.today().timetuple().tm_yday % len(QUOTES)
    quote, author = QUOTES[day_idx]
    svg = f"""<svg width="900" height="126" viewBox="0 0 900 126" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="fLine" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0"/>
      <stop offset="50%" stop-color="{DIAMOND}" stop-opacity="0.85"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <rect x="2" y="2" width="896" height="122" rx="16" fill="{CARD_BG}" stroke="{BORDER}" stroke-width="1.5"/>
  <line x1="140" y1="20" x2="760" y2="20" stroke="url(#fLine)" stroke-width="1.4"/>
  <text x="450" y="62" text-anchor="middle" fill="{PLATINUM}" font-family="'Segoe UI', Georgia, serif" font-size="16" font-style="italic">“{esc(quote)}”</text>
  <text x="450" y="90" text-anchor="middle" fill="{DIAMOND}" font-family="Consolas, monospace" font-size="12" font-weight="700">— {esc(author)}</text>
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
    print("✓ Diamond Shiny animated SVGs generated inside /assets!")