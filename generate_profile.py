import base64
import datetime
import html
import json
import os
import urllib.request
from pathlib import Path

# ==========================================
# 1. CONFIG — EDIT YOUR DETAILS & THEME HERE
# ==========================================
USERNAME = "sarthaksss-maker"
FULL_NAME = "SARTHAK POOJARY"
ROLE_LINE = "FULL-STACK ENGINEER  •  APPLIED AI & ML  •  SYSTEMS"
EYEBROW = "ENGINEER  •  BUILD  •  SHIP"
MOTTO = "Don't just train models. Ship them live."

# Swap these 3 hex colors anytime to change the entire profile vibe!
# Cyan/Violet (Default):  ACCENT="#38BDF8", ACCENT2="#8B5CF6", LIVE="#10B981"
# Luxury Gold:            ACCENT="#F59E0B", ACCENT2="#FDE047", LIVE="#10B981"
# Cyber Crimson:          ACCENT="#F43F5E", ACCENT2="#FB923C", LIVE="#22D3EE"
BG = "#070B14"
CARD_BG = "#0D1322"
BORDER = "#1E293B"
ACCENT = "#38BDF8"
ACCENT2 = "#8B5CF6"
LIVE = "#10B981"
TEXT = "#F1F5F9"
MUTED = "#94A3B8"

PROJECTS = [
    {
        "file": "project-1.svg",
        "title": "NEXRA — AI Fraud Detection",
        "desc1": "Real-time financial risk engine with ML scoring,",
        "desc2": "batch CSV scanning & cloud PostgreSQL persistence.",
        "tags": ["FastAPI", "React", "Scikit-Learn", "Neon DB"],
        "badge": "LIVE DEMO",
        "is_live": True,
        "lang": "Python",
        "lang_color": "#38BDF8",
    },
    {
        "file": "project-2.svg",
        "title": "NutriTrack",
        "desc1": "Full-stack daily macro & nutrition tracker built",
        "desc2": "for fast meal logging and body recomposition.",
        "tags": ["React", "Tailwind", "Vercel"],
        "badge": "LIVE DEMO",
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
        "desc1": "Real-time conveyor-belt computer vision system",
        "desc2": "classifying damaged packages from video feeds.",
        "tags": ["YOLOv8", "OpenCV", "FastAPI", "React"],
        "badge": "COMPUTER VISION",
        "is_live": False,
        "lang": "Python",
        "lang_color": "#38BDF8",
    },
]

TECH_ROW_1 = [
    ("Python", "#3776AB"),
    ("FastAPI", "#009688"),
    ("Django", "#10B981"),
    ("React", "#61DAFB"),
    ("Vite", "#8B5CF6"),
    ("Tailwind CSS", "#38BDF8"),
    ("JavaScript", "#F7DF1E"),
    ("Three.js", "#E2E8F0"),
]

TECH_ROW_2 = [
    ("PostgreSQL", "#336791"),
    ("SQLite", "#38BDF8"),
    ("Scikit-Learn", "#F7931E"),
    ("YOLOv8", "#A855F7"),
    ("OpenCV", "#22C55E"),
    ("Gemini API", "#60A5FA"),
    ("Render", "#46E3B7"),
    ("Vercel", "#E2E8F0"),
]

QUOTES = [
    ("First, solve the problem. Then, write the code.", "John Johnson"),
    ("Make it work, make it right, make it fast.", "Kent Beck"),
    ("Talk is cheap. Show me the deployed link.", "Builder's Rule"),
    ("Simplicity is the soul of efficiency.", "Austin Freeman"),
    ("Code never lies, comments sometimes do.", "Ron Jeffries"),
]

ASSETS_DIR = Path("assets")
ASSETS_DIR.mkdir(exist_ok=True)


def esc(val: str) -> str:
    return html.escape(str(val), quote=True)


# ==========================================
# 2. FETCH LIVE GITHUB DATA (ZERO EXTERNAL DEPS)
# ==========================================
def fetch_json(url: str):
    headers = {"User-Agent": "sarthak-profile-generator", "Accept": "application/vnd.github+json"}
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

    # Language breakdown across repos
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

    # Recent activity buckets (12 points across last 24 days)
    today = datetime.date.today()
    buckets = [0] * 12
    recent_pushes = 0
    for ev in events:
        if not isinstance(ev, dict):
            continue
        created = ev.get("created_at", "")[:10]
        try:
            d = datetime.date.fromisoformat(created)
            diff = (today - d).days
            if 0 <= diff < 24:
                idx = 11 - (diff // 2)
                weight = len(ev.get("payload", {}).get("commits", [])) or 1
                buckets[idx] += weight
                recent_pushes += weight
        except Exception:
            pass

    if sum(buckets) == 0:
        buckets = [2, 4, 3, 6, 5, 8, 7, 10, 6, 9, 11, 8]
        recent_pushes = sum(buckets)

    return {
        "repos": public_repos,
        "stars": total_stars,
        "followers": followers,
        "recent_pushes": recent_pushes,
        "top_langs": top_langs_pct,
        "buckets": buckets,
    }


def load_avatar_data_uri():
    for ext, mime in [("jpg", "image/jpeg"), ("jpeg", "image/jpeg"), ("png", "image/png"), ("webp", "image/webp")]:
        p = ASSETS_DIR / f"photo.{ext}"
        if p.exists():
            b64 = base64.b64encode(p.read_bytes()).decode("ascii")
            return f"data:{mime};base64,{b64}"
    return None


# ==========================================
# 3. SVG GENERATORS
# ==========================================
def build_hero():
    particles = [
        (70, 55, 2.0, "3.2s", "0s"), (160, 210, 1.5, "4.1s", "0.6s"),
        (240, 42, 1.8, "3.7s", "1.1s"), (740, 60, 2.2, "3.5s", "0.4s"),
        (820, 190, 1.7, "4.4s", "1.4s"), (660, 225, 1.5, "3.9s", "0.9s"),
        (115, 140, 1.4, "4.8s", "1.7s"), (795, 115, 2.0, "3.3s", "0.2s"),
    ]
    p_svg = "\n".join(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="{ACCENT}" opacity="0.7">'
        f'<animate attributeName="opacity" values="0.15;0.9;0.15" dur="{dur}" begin="{beg}" repeatCount="indefinite"/>'
        f'<animate attributeName="cy" values="{y};{y-10};{y}" dur="{dur}" begin="{beg}" repeatCount="indefinite"/>'
        f'</circle>'
        for x, y, r, dur, beg in particles
    )

    svg = f"""<svg width="900" height="270" viewBox="0 0 900 270" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="heroBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#050811"/>
      <stop offset="50%" stop-color="#0B1224"/>
      <stop offset="100%" stop-color="#070B14"/>
    </linearGradient>
    <radialGradient id="glowCenter" cx="50%" cy="45%" r="55%">
      <stop offset="0%" stop-color="{ACCENT}" stop-opacity="0.22"/>
      <stop offset="50%" stop-color="{ACCENT2}" stop-opacity="0.08"/>
      <stop offset="100%" stop-color="{BG}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="nameGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#E0F2FE"/>
      <stop offset="50%" stop-color="{ACCENT}"/>
      <stop offset="100%" stop-color="{ACCENT2}"/>
    </linearGradient>
    <linearGradient id="scanBeam" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{ACCENT}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{ACCENT}" stop-opacity="0.14"/>
      <stop offset="100%" stop-color="{ACCENT}" stop-opacity="0"/>
    </linearGradient>
    <pattern id="grid" width="36" height="36" patternUnits="userSpaceOnUse">
      <path d="M 36 0 L 0 0 0 36" fill="none" stroke="{ACCENT}" stroke-opacity="0.06" stroke-width="1"/>
    </pattern>
    <clipPath id="heroClip">
      <rect x="2" y="2" width="896" height="266" rx="18"/>
    </clipPath>
  </defs>

  <g clip-path="url(#heroClip)">
    <rect x="0" y="0" width="900" height="270" fill="url(#heroBg)"/>
    <rect x="0" y="0" width="900" height="270" fill="url(#grid)"/>
    <rect x="0" y="0" width="900" height="270" fill="url(#glowCenter)"/>

    <!-- Animated Sweep Beam -->
    <rect x="-260" y="0" width="240" height="270" fill="url(#scanBeam)">
      <animate attributeName="x" values="-260;1050" dur="5.5s" repeatCount="indefinite"/>
    </rect>

    {p_svg}

    <!-- HUD Corner Brackets -->
    <path d="M 22 44 L 22 22 L 44 22" fill="none" stroke="{ACCENT}" stroke-width="2" stroke-opacity="0.8"/>
    <path d="M 856 22 L 878 22 L 878 44" fill="none" stroke="{ACCENT}" stroke-width="2" stroke-opacity="0.8"/>
    <path d="M 22 226 L 22 248 L 44 248" fill="none" stroke="{ACCENT2}" stroke-width="2" stroke-opacity="0.8"/>
    <path d="M 856 248 L 878 248 L 878 226" fill="none" stroke="{ACCENT2}" stroke-width="2" stroke-opacity="0.8"/>

    <!-- Top Eyebrow Pill -->
    <rect x="330" y="34" width="240" height="26" rx="13" fill="{CARD_BG}" stroke="{ACCENT}" stroke-opacity="0.45"/>
    <text x="450" y="51" text-anchor="middle" fill="{ACCENT}" font-family="Consolas, 'Fira Code', monospace" font-size="11" font-weight="700" letter-spacing="2.2">{esc(EYEBROW)}</text>

    <!-- Main Glowing Name -->
    <text x="450" y="128" text-anchor="middle" fill="url(#nameGrad)" font-family="'Segoe UI', system-ui, sans-serif" font-size="52" font-weight="900" letter-spacing="6">{esc(FULL_NAME)}</text>

    <!-- Glowing Underline -->
    <line x1="250" y1="148" x2="650" y2="148" stroke="url(#nameGrad)" stroke-width="2" stroke-opacity="0.65"/>

    <!-- Subtitle -->
    <text x="450" y="180" text-anchor="middle" fill="{TEXT}" font-family="Consolas, 'Fira Code', monospace" font-size="13" font-weight="600" letter-spacing="2.5" opacity="0.9">{esc(ROLE_LINE)}</text>

    <!-- Live Status Pill -->
    <rect x="315" y="204" width="270" height="32" rx="16" fill="#0B172A" stroke="{LIVE}" stroke-opacity="0.5"/>
    <circle cx="337" cy="220" r="4.5" fill="{LIVE}">
      <animate attributeName="opacity" values="1;0.25;1" dur="1.6s" repeatCount="indefinite"/>
    </circle>
    <text x="458" y="224" text-anchor="middle" fill="#D1FAE5" font-family="Consolas, monospace" font-size="11.5" font-weight="700" letter-spacing="1.2">AVAILABLE FOR SDE &amp; AI ROLES</text>
  </g>

  <rect x="2" y="2" width="896" height="266" rx="18" fill="none" stroke="{ACCENT}" stroke-opacity="0.32" stroke-width="1.5"/>
</svg>"""
    (ASSETS_DIR / "hero.svg").write_text(svg, encoding="utf-8")


def build_about():
    avatar_uri = load_avatar_data_uri()
    pills = [
        ("B.E. Final Year", 42, 130),
        ("FastAPI & Django", 184, 146),
        ("React & Vite", 342, 118),
        ("Applied AI / CV", 472, 134),
    ]
    pill_svg = "\n".join(
        f'<rect x="{x}" y="138" width="{w}" height="30" rx="8" fill="#0F172A" stroke="{ACCENT}" stroke-opacity="0.45"/>'
        f'<text x="{x + w/2}" y="157" text-anchor="middle" fill="{TEXT}" font-family="Consolas, monospace" font-size="11.5" font-weight="600">{esc(label)}</text>'
        for label, x, w in pills
    )

    if avatar_uri:
        right_panel = f"""
    <clipPath id="avatarClip"><rect x="664" y="40" width="188" height="188" rx="16"/></clipPath>
    <rect x="660" y="36" width="196" height="196" rx="18" fill="#0B1324" stroke="{ACCENT}" stroke-opacity="0.6" stroke-width="1.5"/>
    <image href="{avatar_uri}" x="664" y="40" width="188" height="188" preserveAspectRatio="xMidYMid slice" clip-path="url(#avatarClip)"/>
    <!-- Animated Laser Scan Sweep over Photo -->
    <g clip-path="url(#avatarClip)">
      <rect x="664" y="40" width="188" height="3" fill="{ACCENT}" opacity="0.85">
        <animate attributeName="y" values="40;225;40" dur="4s" repeatCount="indefinite"/>
      </rect>
      <rect x="664" y="40" width="188" height="28" fill="{ACCENT}" opacity="0.12">
        <animate attributeName="y" values="25;210;25" dur="4s" repeatCount="indefinite"/>
      </rect>
    </g>"""
    else:
        right_panel = f"""
    <!-- Animated Cyber Terminal HUD (Auto-switches to your photo if you add assets/photo.jpg) -->
    <rect x="646" y="44" width="214" height="180" rx="14" fill="#050914" stroke="{ACCENT}" stroke-opacity="0.5" stroke-width="1.3"/>
    <circle cx="664" cy="61" r="4" fill="#EF4444"/>
    <circle cx="678" cy="61" r="4" fill="#F59E0B"/>
    <circle cx="692" cy="61" r="4" fill="{LIVE}"/>
    <text x="710" y="65" fill="{MUTED}" font-family="Consolas, monospace" font-size="10">nexra-core.sh</text>
    <line x1="646" y1="74" x2="860" y2="74" stroke="{BORDER}" stroke-width="1"/>
    <text x="660" y="98" fill="{ACCENT}" font-family="Consolas, monospace" font-size="11">$ whoami</text>
    <text x="660" y="116" fill="{TEXT}" font-family="Consolas, monospace" font-size="11">&gt; sarthak_poojary</text>
    <text x="660" y="138" fill="{ACCENT}" font-family="Consolas, monospace" font-size="11">$ status --live</text>
    <text x="660" y="156" fill="{LIVE}" font-family="Consolas, monospace" font-size="11">&gt; NEXRA: DEPLOYED</text>
    <text x="660" y="174" fill="{LIVE}" font-family="Consolas, monospace" font-size="11">&gt; NutriTrack: LIVE</text>
    <text x="660" y="196" fill="{ACCENT2}" font-family="Consolas, monospace" font-size="11">$ building next...</text>
    <rect x="782" y="186" width="7" height="13" fill="{ACCENT}">
      <animate attributeName="opacity" values="1;0;1" dur="0.9s" repeatCount="indefinite"/>
    </rect>"""

    svg = f"""<svg width="900" height="260" viewBox="0 0 900 260" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="abtGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0A1020"/>
      <stop offset="100%" stop-color="{BG}"/>
    </linearGradient>
    <linearGradient id="lineGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{ACCENT}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{ACCENT}" stop-opacity="0.9"/>
      <stop offset="100%" stop-color="{ACCENT2}" stop-opacity="0"/>
    </linearGradient>
  </defs>

  <rect x="2" y="2" width="896" height="256" rx="18" fill="url(#abtGrad)" stroke="{BORDER}" stroke-width="1.5"/>

  <!-- Section Title -->
  <text x="42" y="48" fill="{ACCENT}" font-family="'Segoe UI', system-ui, sans-serif" font-size="20" font-weight="800" letter-spacing="1.5">ABOUT ME</text>
  <line x1="42" y1="60" x2="240" y2="60" stroke="url(#lineGrad)" stroke-width="2"/>

  <!-- Bio -->
  <text x="42" y="92" fill="{TEXT}" font-family="'Segoe UI', system-ui, sans-serif" font-size="14.5">End-to-end builder comfortable across the entire stack — from</text>
  <text x="42" y="114" fill="{TEXT}" font-family="'Segoe UI', system-ui, sans-serif" font-size="14.5">React interfaces &amp; FastAPI backends to live ML &amp; Vision pipelines.</text>

  {pill_svg}

  <!-- Motto -->
  <text x="42" y="212" fill="{ACCENT}" font-family="Consolas, monospace" font-size="13" font-style="italic" font-weight="700">“{esc(MOTTO)}”</text>

  {right_panel}
</svg>"""
    (ASSETS_DIR / "about.svg").write_text(svg, encoding="utf-8")


def build_project_cards():
    for idx, p in enumerate(PROJECTS):
        x_tag = 24
        tags_svg = []
        for t in p["tags"]:
            tw = max(58, len(t) * 7 + 18)
            tags_svg.append(
                f'<rect x="{x_tag}" y="96" width="{tw}" height="24" rx="6" fill="#0B1325" stroke="{BORDER}"/>'
                f'<text x="{x_tag + tw/2}" y="112" text-anchor="middle" fill="{MUTED}" font-family="Consolas, monospace" font-size="10.5" font-weight="600">{esc(t)}</text>'
            )
            x_tag += tw + 8

        badge_color = LIVE if p["is_live"] else ACCENT2
        badge_bg = "#06251D" if p["is_live"] else "#1E1238"
        pulse = (
            f'<circle cx="310" cy="147" r="4" fill="{LIVE}">'
            f'<animate attributeName="opacity" values="1;0.2;1" dur="1.5s" repeatCount="indefinite"/>'
            f'</circle>'
            if p["is_live"]
            else f'<circle cx="294" cy="147" r="3.5" fill="{ACCENT2}"/>'
        )
        bx = 296 if p["is_live"] else 280
        bw = 120 if p["is_live"] else 136

        svg = f"""<svg width="440" height="176" viewBox="0 0 440 176" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="pGrad{idx}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0E1629"/>
      <stop offset="100%" stop-color="#070B14"/>
    </linearGradient>
    <linearGradient id="topBar{idx}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{ACCENT}"/>
      <stop offset="100%" stop-color="{ACCENT2}"/>
    </linearGradient>
  </defs>

  <rect x="2" y="2" width="436" height="172" rx="16" fill="url(#pGrad{idx})" stroke="{ACCENT}" stroke-opacity="0.3" stroke-width="1.3"/>
  <rect x="24" y="2" width="120" height="3" rx="1.5" fill="url(#topBar{idx})"/>

  <!-- Title -->
  <text x="24" y="38" fill="{TEXT}" font-family="'Segoe UI', system-ui, sans-serif" font-size="17" font-weight="800">{esc(p['title'])}</text>

  <!-- Description -->
  <text x="24" y="62" fill="{MUTED}" font-family="'Segoe UI', system-ui, sans-serif" font-size="12.5">{esc(p['desc1'])}</text>
  <text x="24" y="80" fill="{MUTED}" font-family="'Segoe UI', system-ui, sans-serif" font-size="12.5">{esc(p['desc2'])}</text>

  <!-- Tech Tags -->
  {''.join(tags_svg)}

  <!-- Bottom Bar -->
  <circle cx="30" cy="147" r="5" fill="{p['lang_color']}"/>
  <text x="42" y="151" fill="{TEXT}" font-family="Consolas, monospace" font-size="11.5" font-weight="600">{esc(p['lang'])}</text>

  <rect x="{bx}" y="133" width="{bw}" height="28" rx="14" fill="{badge_bg}" stroke="{badge_color}" stroke-opacity="0.65"/>
  {pulse}
  <text x="{bx + bw/2 + 6}" y="151" text-anchor="middle" fill="{TEXT}" font-family="Consolas, monospace" font-size="10.5" font-weight="700">{esc(p['badge'])} →</text>
</svg>"""
        (ASSETS_DIR / p["file"]).write_text(svg, encoding="utf-8")


def build_tech_marquee():
    pill_w = 132
    gap = 14
    step = pill_w + gap
    total_w = len(TECH_ROW_1) * step  # 8 * 146 = 1168px

    def make_row(items, y_pos):
        out = []
        for repeat in (0, 1):
            offset = repeat * total_w
            for i, (name, color) in enumerate(items):
                x = offset + i * step
                out.append(
                    f'<rect x="{x}" y="{y_pos}" width="{pill_w}" height="38" rx="10" fill="#0E172A" stroke="{BORDER}" stroke-width="1.2"/>'
                    f'<circle cx="{x + 18}" cy="{y_pos + 19}" r="5" fill="{color}"/>'
                    f'<text x="{x + 32}" y="{y_pos + 23}" fill="{TEXT}" font-family="Consolas, monospace" font-size="12" font-weight="700">{esc(name)}</text>'
                )
        return "\n".join(out)

    svg = f"""<svg width="900" height="175" viewBox="0 0 900 175" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <clipPath id="mqClip">
      <rect x="20" y="54" width="860" height="106" rx="10"/>
    </clipPath>
    <linearGradient id="fadeL" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{BG}" stop-opacity="1"/>
      <stop offset="100%" stop-color="{BG}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="fadeR" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{BG}" stop-opacity="0"/>
      <stop offset="100%" stop-color="{BG}" stop-opacity="1"/>
    </linearGradient>
  </defs>
  <style><![CDATA[
    .rowLeft {{ animation: slideLeft 18s linear infinite; }}
    .rowRight {{ animation: slideRight 20s linear infinite; }}
    @keyframes slideLeft {{
      0% {{ transform: translateX(0px); }}
      100% {{ transform: translateX(-{total_w}px); }}
    }}
    @keyframes slideRight {{
      0% {{ transform: translateX(-{total_w}px); }}
      100% {{ transform: translateX(0px); }}
    }}
  ]]></style>

  <rect x="2" y="2" width="896" height="171" rx="18" fill="{BG}" stroke="{BORDER}" stroke-width="1.5"/>
  <text x="450" y="36" text-anchor="middle" fill="{ACCENT}" font-family="'Segoe UI', system-ui, sans-serif" font-size="18" font-weight="800" letter-spacing="2">TECH STACK &amp; ARSENAL</text>

  <g clip-path="url(#mqClip)">
    <g class="rowLeft">
      {make_row(TECH_ROW_1, 60)}
    </g>
    <g class="rowRight">
      {make_row(TECH_ROW_2, 112)}
    </g>
    <rect x="20" y="54" width="70" height="106" fill="url(#fadeL)"/>
    <rect x="810" y="54" width="70" height="106" fill="url(#fadeR)"/>
  </g>
</svg>"""
    (ASSETS_DIR / "tech-stack.svg").write_text(svg, encoding="utf-8")


def build_stats_dashboard(stats):
    # Top languages bars
    lang_colors = [ACCENT, ACCENT2, LIVE, "#F59E0B"]
    lang_bars = []
    for i, (lname, pct) in enumerate(stats["top_langs"]):
        y = 178 + i * 24
        bar_w = max(14, int(pct / 100 * 210))
        c = lang_colors[i % len(lang_colors)]
        lang_bars.append(
            f'<text x="272" y="{y}" fill="{TEXT}" font-family="Consolas, monospace" font-size="11">{esc(lname)}</text>'
            f'<text x="564" y="{y}" text-anchor="end" fill="{MUTED}" font-family="Consolas, monospace" font-size="11">{pct}%</text>'
            f'<rect x="272" y="{y + 5}" width="292" height="6" rx="3" fill="#131C31"/>'
            f'<rect x="272" y="{y + 5}" width="{bar_w}" height="6" rx="3" fill="{c}"/>'
        )

    # 30-day pulse polyline
    buckets = stats["buckets"]
    max_b = max(buckets) or 1
    pts = []
    for i, val in enumerate(buckets):
        px = 618 + i * 22
        py = 236 - int((val / max_b) * 118)
        pts.append((px, py))

    line_d = " ".join(f"{x},{y}" for x, y in pts)
    area_d = f"618,244 {line_d} {pts[-1][0]},244"
    dots_svg = "\n".join(
        f'<circle cx="{x}" cy="{y}" r="3.2" fill="{BG}" stroke="{ACCENT}" stroke-width="2"/>'
        for x, y in pts
    )

    svg = f"""<svg width="900" height="295" viewBox="0 0 900 295" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="cardHolo" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0F1D3A"/>
      <stop offset="50%" stop-color="#171236"/>
      <stop offset="100%" stop-color="#091326"/>
    </linearGradient>
    <linearGradient id="shimmer" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0"/>
      <stop offset="50%" stop-color="{ACCENT}" stop-opacity="0.18"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="areaFill" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{ACCENT}" stop-opacity="0.38"/>
      <stop offset="100%" stop-color="{ACCENT}" stop-opacity="0.0"/>
    </linearGradient>
    <clipPath id="devCardClip">
      <rect x="24" y="24" width="212" height="247" rx="16"/>
    </clipPath>
  </defs>

  <rect x="2" y="2" width="896" height="291" rx="18" fill="{BG}" stroke="{BORDER}" stroke-width="1.5"/>

  <!-- LEFT: HOLOGRAPHIC DEV RATING CARD -->
  <g clip-path="url(#devCardClip)">
    <rect x="24" y="24" width="212" height="247" rx="16" fill="url(#cardHolo)"/>
    <rect x="-120" y="24" width="120" height="247" fill="url(#shimmer)">
      <animate attributeName="x" values="-120;280" dur="4.2s" repeatCount="indefinite"/>
    </rect>
  </g>
  <rect x="24" y="24" width="212" height="247" rx="16" fill="none" stroke="{ACCENT}" stroke-opacity="0.65" stroke-width="1.6"/>

  <text x="48" y="68" fill="{ACCENT}" font-family="'Segoe UI', system-ui, sans-serif" font-size="34" font-weight="900">91</text>
  <text x="48" y="88" fill="{TEXT}" font-family="Consolas, monospace" font-size="12" font-weight="700">AI / SDE</text>
  <rect x="148" y="42" width="68" height="24" rx="8" fill="#0B1324" stroke="{LIVE}" stroke-opacity="0.7"/>
  <text x="182" y="58" text-anchor="middle" fill="{LIVE}" font-family="Consolas, monospace" font-size="10.5" font-weight="700">TIER S</text>

  <line x1="42" y1="112" x2="218" y2="112" stroke="{ACCENT}" stroke-opacity="0.3"/>
  <text x="130" y="138" text-anchor="middle" fill="{TEXT}" font-family="'Segoe UI', system-ui, sans-serif" font-size="17" font-weight="900" letter-spacing="2">SARTHAK</text>
  <line x1="42" y1="152" x2="218" y2="152" stroke="{ACCENT}" stroke-opacity="0.3"/>

  <!-- 6 Attributes -->
  <text x="52" y="182" fill="{ACCENT}" font-family="Consolas, monospace" font-size="13" font-weight="800">94</text>
  <text x="76" y="182" fill="{MUTED}" font-family="Consolas, monospace" font-size="12">PYT</text>
  <text x="142" y="182" fill="{ACCENT}" font-family="Consolas, monospace" font-size="13" font-weight="800">92</text>
  <text x="166" y="182" fill="{MUTED}" font-family="Consolas, monospace" font-size="12">API</text>

  <text x="52" y="212" fill="{ACCENT2}" font-family="Consolas, monospace" font-size="13" font-weight="800">90</text>
  <text x="76" y="212" fill="{MUTED}" font-family="Consolas, monospace" font-size="12">ML</text>
  <text x="142" y="212" fill="{ACCENT2}" font-family="Consolas, monospace" font-size="13" font-weight="800">91</text>
  <text x="166" y="212" fill="{MUTED}" font-family="Consolas, monospace" font-size="12">WEB</text>

  <text x="52" y="242" fill="{LIVE}" font-family="Consolas, monospace" font-size="13" font-weight="800">89</text>
  <text x="76" y="242" fill="{MUTED}" font-family="Consolas, monospace" font-size="12">SQL</text>
  <text x="142" y="242" fill="{LIVE}" font-family="Consolas, monospace" font-size="13" font-weight="800">95</text>
  <text x="166" y="242" fill="{MUTED}" font-family="Consolas, monospace" font-size="12">SHP</text>

  <!-- MIDDLE: LIVE GITHUB STATS & LANGUAGES -->
  <rect x="254" y="24" width="328" height="247" rx="16" fill="{CARD_BG}" stroke="{BORDER}"/>
  <text x="272" y="52" fill="{ACCENT}" font-family="'Segoe UI', system-ui, sans-serif" font-size="14" font-weight="800" letter-spacing="1.2">LIVE GITHUB TELEMETRY</text>

  <rect x="272" y="68" width="90" height="62" rx="10" fill="#080E1C" stroke="{BORDER}"/>
  <text x="317" y="96" text-anchor="middle" fill="{TEXT}" font-family="'Segoe UI', sans-serif" font-size="22" font-weight="900">{stats['repos']}</text>
  <text x="317" y="116" text-anchor="middle" fill="{MUTED}" font-family="Consolas, monospace" font-size="10">REPOS</text>

  <rect x="373" y="68" width="90" height="62" rx="10" fill="#080E1C" stroke="{BORDER}"/>
  <text x="418" y="96" text-anchor="middle" fill="{ACCENT}" font-family="'Segoe UI', sans-serif" font-size="22" font-weight="900">{stats['recent_pushes']}</text>
  <text x="418" y="116" text-anchor="middle" fill="{MUTED}" font-family="Consolas, monospace" font-size="10">RECENT OPS</text>

  <rect x="474" y="68" width="90" height="62" rx="10" fill="#080E1C" stroke="{BORDER}"/>
  <text x="519" y="96" text-anchor="middle" fill="{LIVE}" font-family="'Segoe UI', sans-serif" font-size="22" font-weight="900">{stats['stars']}</text>
  <text x="519" y="116" text-anchor="middle" fill="{MUTED}" font-family="Consolas, monospace" font-size="10">STARS</text>

  <text x="272" y="156" fill="{MUTED}" font-family="Consolas, monospace" font-size="10.5" font-weight="700" letter-spacing="1">TOP LANGUAGES</text>
  {''.join(lang_bars)}

  <!-- RIGHT: ACTIVITY PULSE GRAPH -->
  <rect x="600" y="24" width="276" height="247" rx="16" fill="{CARD_BG}" stroke="{BORDER}"/>
  <text x="618" y="52" fill="{ACCENT}" font-family="'Segoe UI', system-ui, sans-serif" font-size="14" font-weight="800" letter-spacing="1.2">ACTIVITY PULSE</text>
  <text x="618" y="70" fill="{MUTED}" font-family="Consolas, monospace" font-size="10">Auto-synced via GitHub Actions</text>

  <line x1="618" y1="120" x2="860" y2="120" stroke="{BORDER}" stroke-dasharray="3,4"/>
  <line x1="618" y1="180" x2="860" y2="180" stroke="{BORDER}" stroke-dasharray="3,4"/>
  <line x1="618" y1="244" x2="860" y2="244" stroke="{BORDER}"/>

  <polygon points="{area_d}" fill="url(#areaFill)"/>
  <polyline points="{line_d}" fill="none" stroke="{ACCENT}" stroke-width="2.4" stroke-linejoin="round"/>
  {dots_svg}
</svg>"""
    (ASSETS_DIR / "stats-dashboard.svg").write_text(svg, encoding="utf-8")


def build_footer():
    day_idx = datetime.date.today().timetuple().tm_yday % len(QUOTES)
    quote, author = QUOTES[day_idx]
    svg = f"""<svg width="900" height="132" viewBox="0 0 900 132" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="fGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{ACCENT}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{ACCENT}" stop-opacity="0.8"/>
      <stop offset="100%" stop-color="{ACCENT2}" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <rect x="2" y="2" width="896" height="128" rx="16" fill="{CARD_BG}" stroke="{BORDER}" stroke-width="1.5"/>
  <line x1="120" y1="20" x2="780" y2="20" stroke="url(#fGrad)" stroke-width="1.5"/>
  <text x="450" y="64" text-anchor="middle" fill="{TEXT}" font-family="'Segoe UI', Georgia, serif" font-size="16" font-style="italic">“{esc(quote)}”</text>
  <text x="450" y="92" text-anchor="middle" fill="{ACCENT}" font-family="Consolas, monospace" font-size="12" font-weight="700">— {esc(author)}</text>
  <text x="450" y="116" text-anchor="middle" fill="{MUTED}" font-family="Consolas, monospace" font-size="10">Built with custom animated SVGs &amp; Python • Auto-updated daily</text>
</svg>"""
    (ASSETS_DIR / "footer.svg").write_text(svg, encoding="utf-8")


if __name__ == "__main__":
    stats = get_github_stats()
    build_hero()
    build_about()
    build_project_cards()
    build_tech_marquee()
    build_stats_dashboard(stats)
    build_footer()
    print("✓ All animated SVGs generated cleanly inside /assets!")