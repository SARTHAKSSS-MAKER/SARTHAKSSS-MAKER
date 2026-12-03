import base64
import datetime
import html
import io
import json
import math
import os
import re
import urllib.parse
import urllib.request
from pathlib import Path

# ==========================================
# 1. PROFILE CONFIG — PRISMATIC DIAMOND EDITION
# ==========================================
USERNAME = "SARTHAKSSS-MAKER"
FULL_NAME = "SARTHAK POOJARY"
CARD_NAME = "S. POOJARY"
SUBTITLE = "FULL-STACK  •  AI-ML  •  DSA"
MOTTO = "I like building things that actually run live, not just sit in folders."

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
LIVE = "#10B981"
MUTED = "#94A3B8"

PROJECTS = [
    {
        "file": "project-1.svg",
        "title": "NEXRA — Fraud Risk Detection",
        "desc1": "Checks financial transactions for fraud using ML,",
        "desc2": "with CSV batch uploads and Neon DB history.",
        "tags": ["FastAPI", "React", "Scikit-Learn", "Neon DB"],
        "lang": "Python",
        "lang_color": "#38BDF8",
    },
    {
        "file": "project-2.svg",
        "title": "NutriTrack — Meal & Macro Tracker",
        "desc1": "Scan food photos or type what you ate to get",
        "desc2": "instant calories, protein, and daily macro logs.",
        "tags": ["React", "FastAPI", "Gemini API", "Vercel"],
        "lang": "JavaScript",
        "lang_color": "#FACC15",
    },
    {
        "file": "project-3.svg",
        "title": "ResumeIQ — Resume & ATS Checker",
        "desc1": "Upload a resume to check ATS score, skill gaps,",
        "desc2": "role fit, and export a clean feedback report.",
        "tags": ["Python", "Django", "Gemini API", "PostgreSQL"],
        "lang": "Python",
        "lang_color": "#38BDF8",
    },
    {
        "file": "project-4.svg",
        "title": "CanteenPro — Smart Canteen Ordering",
        "desc1": "Digital menu and fast food ordering app built",
        "desc2": "to cut canteen queues with live order tracking.",
        "tags": ["Python", "Flask", "HTML / CSS", "SQLite"],
        "lang": "Python",
        "lang_color": "#34D399",
    },
]

# 5 Non-Overlapping Staggered Honeycomb Clusters
DOMAIN_CLUSTERS = [
    {
        "title": "FRONTEND & STYLING",
        "accent": "#38BDF8",
        "cx": 235,
        "cy": 232,
        "label_y": 82,
        "items": [
            ("React", "react", "#38BDF8"),
            ("Vite", "vite", "#C084FC"),
            ("JavaScript", "js", "#FACC15"),
            ("HTML5", "html", "#FB923C"),
            ("CSS3", "css", "#60A5FA"),
            ("Tailwind", "tailwind", "#2DD4BF"),
            ("Three.js", "three", "#FFFFFF"),
        ],
    },
    {
        "title": "BACKEND & FRAMEWORKS",
        "accent": "#34D399",
        "cx": 665,
        "cy": 202,
        "label_y": 82,
        "items": [
            ("Python", "python", "#38BDF8"),
            ("FastAPI", "fastapi", "#2DD4BF"),
            ("Django", "django", "#34D399"),
            ("Flask", "flask", "#E2E8F0"),
            ("REST APIs", "api", "#7DD3FC"),
        ],
    },
    {
        "title": "DATABASES",
        "accent": "#60A5FA",
        "cx": 148,
        "cy": 496,
        "label_y": 378,
        "items": [
            ("PostgreSQL", "pg", "#60A5FA"),
            ("MySQL", "mysql", "#38BDF8"),
            ("Neon DB", "neon", "#4ADE80"),
            ("SQLite", "sqlite", "#93C5FD"),
        ],
    },
    {
        "title": "AI / ML & VISION",
        "accent": "#C084FC",
        "cx": 448,
        "cy": 496,
        "label_y": 378,
        "items": [
            ("Gemini API", "gemini", "#7DD3FC"),
            ("Scikit-Learn", "sklearn", "#FB923C"),
            ("YOLOv8", "yolo", "#E879F9"),
            ("OpenCV", "opencv", "#4ADE80"),
            ("Pandas", "pandas", "#A78BFA"),
            ("NumPy", "numpy", "#38BDF8"),
        ],
    },
    {
        "title": "DEPLOY & TOOLS",
        "accent": "#F8FAFC",
        "cx": 746,
        "cy": 496,
        "label_y": 378,
        "items": [
            ("Vercel", "vercel", "#FFFFFF"),
            ("Render", "render", "#5EEAD4"),
            ("Git", "git", "#F97316"),
            ("GitHub", "github", "#E2E8F0"),
            ("VS Code", "vscode", "#38BDF8"),
        ],
    },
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
        f'<circle cx="{x}" cy="{y}" r="{size * 0.35:.1f}" fill="{ICE}" opacity="0.32"/>'
        f'<polygon points="{diag}" fill="{DIAMOND}" opacity="0.5"/>'
        f'<polygon points="{pts}" fill="{color}"/>'
        f'<animate attributeName="opacity" values="0.15;1;0.15" dur="{dur}" begin="{begin}" repeatCount="indefinite"/>'
        f"</g>"
    )


def render_tech_logo(kind: str, cx: float, cy: float, color: str) -> str:
    x, y = cx, cy
    if kind == "react":
        return (
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2" fill="{color}"/>'
            f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="9" ry="3.4" fill="none" stroke="{color}" stroke-width="1.2"/>'
            f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="9" ry="3.4" fill="none" stroke="{color}" stroke-width="1.2" transform="rotate(60 {x:.1f} {y:.1f})"/>'
            f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="9" ry="3.4" fill="none" stroke="{color}" stroke-width="1.2" transform="rotate(-60 {x:.1f} {y:.1f})"/>'
        )
    if kind == "vite":
        return (
            f'<polygon points="{x-7.5:.1f},{y-6.5:.1f} {x+7.5:.1f},{y-6.5:.1f} {x:.1f},{y+8:.1f}" fill="none" stroke="{color}" stroke-width="1.3"/>'
            f'<polyline points="{x+1:.1f},{y-4.5:.1f} {x-2:.1f},{y+1:.1f} {x+2:.1f},{y+1:.1f} {x-1:.1f},{y+6.5:.1f}" fill="none" stroke="#FACC15" stroke-width="1.3"/>'
        )
    if kind == "js":
        return (
            f'<rect x="{x-7.5:.1f}" y="{y-7.5:.1f}" width="15" height="15" rx="2.5" fill="{color}" fill-opacity="0.2" stroke="{color}" stroke-width="1.3"/>'
            f'<text x="{x:.1f}" y="{y+3.2:.1f}" text-anchor="middle" fill="{color}" font-family="Consolas, monospace" font-size="9" font-weight="900">JS</text>'
        )
    if kind == "html":
        return (
            f'<polygon points="{x-6.5:.1f},{y-7.5:.1f} {x+6.5:.1f},{y-7.5:.1f} {x+5:.1f},{y+5.5:.1f} {x:.1f},{y+8:.1f} {x-5:.1f},{y+5.5:.1f}" fill="none" stroke="{color}" stroke-width="1.3"/>'
            f'<text x="{x:.1f}" y="{y+2.2:.1f}" text-anchor="middle" fill="{color}" font-family="Consolas, monospace" font-size="7" font-weight="900">&lt;/&gt;</text>'
        )
    if kind == "css":
        return (
            f'<polygon points="{x-6.5:.1f},{y-7.5:.1f} {x+6.5:.1f},{y-7.5:.1f} {x+5:.1f},{y+5.5:.1f} {x:.1f},{y+8:.1f} {x-5:.1f},{y+5.5:.1f}" fill="none" stroke="{color}" stroke-width="1.3"/>'
            f'<text x="{x:.1f}" y="{y+2.8:.1f}" text-anchor="middle" fill="{color}" font-family="Consolas, monospace" font-size="9" font-weight="900">#</text>'
        )
    if kind == "tailwind":
        return (
            f'<path d="M {x-8:.1f} {y-1:.1f} Q {x-4:.1f} {y-6.5:.1f} {x:.1f} {y-1:.1f} T {x+8:.1f} {y-1:.1f}" fill="none" stroke="{color}" stroke-width="1.5" stroke-linecap="round"/>'
            f'<path d="M {x-8:.1f} {y+3.5:.1f} Q {x-4:.1f} {y-2:.1f} {x:.1f} {y+3.5:.1f} T {x+8:.1f} {y+3.5:.1f}" fill="none" stroke="{color}" stroke-width="1.5" stroke-linecap="round"/>'
        )
    if kind == "three":
        return (
            f'<polygon points="{x:.1f},{y-8:.1f} {x+8:.1f},{y+6.5:.1f} {x-8:.1f},{y+6.5:.1f}" fill="none" stroke="{color}" stroke-width="1.3"/>'
            f'<polygon points="{x:.1f},{y-1:.1f} {x+4:.1f},{y+6.5:.1f} {x-4:.1f},{y+6.5:.1f}" fill="none" stroke="{color}" stroke-width="1.1"/>'
        )
    if kind == "python":
        return (
            f'<rect x="{x-6.5:.1f}" y="{y-6.5:.1f}" width="8.5" height="6.5" rx="2.2" fill="none" stroke="#38BDF8" stroke-width="1.3"/>'
            f'<rect x="{x-2:.1f}" y="{y:.1f}" width="8.5" height="6.5" rx="2.2" fill="none" stroke="#FACC15" stroke-width="1.3"/>'
        )
    if kind == "fastapi":
        return (
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7.8" fill="none" stroke="{color}" stroke-width="1.3"/>'
            f'<polygon points="{x+1:.1f},{y-4.5:.1f} {x-3:.1f},{y+1:.1f} {x+0.5:.1f},{y+1:.1f} {x-1:.1f},{y+5:.1f} {x+3:.1f},{y-0.5:.1f} {x-0.5:.1f},{y-0.5:.1f}" fill="{color}"/>'
        )
    if kind == "django":
        return (
            f'<rect x="{x-7.5:.1f}" y="{y-7.5:.1f}" width="15" height="15" rx="3" fill="{color}" fill-opacity="0.18" stroke="{color}" stroke-width="1.3"/>'
            f'<text x="{x:.1f}" y="{y+3.2:.1f}" text-anchor="middle" fill="{color}" font-family="Georgia, serif" font-size="9" font-weight="900">dj</text>'
        )
    if kind == "flask":
        return (
            f'<path d="M {x-3:.1f} {y-7.5:.1f} L {x+3:.1f} {y-7.5:.1f} M {x-2:.1f} {y-7.5:.1f} L {x-2:.1f} {y-2.5:.1f} L {x-6.5:.1f} {y+6.5:.1f} L {x+6.5:.1f} {y+6.5:.1f} L {x+2:.1f} {y-2.5:.1f} L {x+2:.1f} {y-7.5:.1f}" fill="none" stroke="{color}" stroke-width="1.3" stroke-linejoin="round"/>'
        )
    if kind == "api":
        return (
            f'<circle cx="{x-5.5:.1f}" cy="{y:.1f}" r="2.2" fill="{color}"/>'
            f'<circle cx="{x+5.5:.1f}" cy="{y-3.8:.1f}" r="2" fill="{color}"/>'
            f'<circle cx="{x+5.5:.1f}" cy="{y+3.8:.1f}" r="2" fill="{color}"/>'
            f'<line x1="{x-3.2:.1f}" y1="{y:.1f}" x2="{x+3.5:.1f}" y2="{y-3.8:.1f}" stroke="{color}" stroke-width="1.2"/>'
            f'<line x1="{x-3.2:.1f}" y1="{y:.1f}" x2="{x+3.5:.1f}" y2="{y+3.8:.1f}" stroke="{color}" stroke-width="1.2"/>'
        )
    if kind in ("pg", "mysql", "neon", "sqlite"):
        return (
            f'<ellipse cx="{x:.1f}" cy="{y-5:.1f}" rx="7" ry="2.5" fill="none" stroke="{color}" stroke-width="1.3"/>'
            f'<path d="M {x-7:.1f} {y-5:.1f} L {x-7:.1f} {y+5:.1f} A 7 2.5 0 0 0 {x+7:.1f} {y+5:.1f} L {x+7:.1f} {y-5:.1f}" fill="none" stroke="{color}" stroke-width="1.3"/>'
            f'<path d="M {x-7:.1f} {y:.1f} A 7 2.5 0 0 0 {x+7:.1f} {y:.1f}" fill="none" stroke="{color}" stroke-width="1.1"/>'
        )
    if kind == "gemini":
        return (
            f'<polygon points="{x:.1f},{y-8:.1f} {x+2.2:.1f},{y-2.2:.1f} {x+8:.1f},{y:.1f} {x+2.2:.1f},{y+2.2:.1f} {x:.1f},{y+8:.1f} {x-2.2:.1f},{y+2.2:.1f} {x-8:.1f},{y:.1f} {x-2.2:.1f},{y-2.2:.1f}" fill="{color}"/>'
        )
    if kind == "sklearn":
        return (
            f'<circle cx="{x-2.8:.1f}" cy="{y+1.8:.1f}" r="4.6" fill="none" stroke="#FB923C" stroke-width="1.3"/>'
            f'<circle cx="{x+3.8:.1f}" cy="{y-2.8:.1f}" r="3.4" fill="none" stroke="#38BDF8" stroke-width="1.3"/>'
        )
    if kind == "yolo":
        return (
            f'<path d="M {x-7.5:.1f} {y-3.5:.1f} L {x-7.5:.1f} {y-7.5:.1f} L {x-3.5:.1f} {y-7.5:.1f} M {x+3.5:.1f} {y-7.5:.1f} L {x+7.5:.1f} {y-7.5:.1f} L {x+7.5:.1f} {y-3.5:.1f} M {x-7.5:.1f} {y+3.5:.1f} L {x-7.5:.1f} {y+7.5:.1f} L {x-3.5:.1f} {y+7.5:.1f} M {x+3.5:.1f} {y+7.5:.1f} L {x+7.5:.1f} {y+7.5:.1f} L {x+7.5:.1f} {y+3.5:.1f}" fill="none" stroke="{color}" stroke-width="1.3"/>'
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.2" fill="{color}"/>'
        )
    if kind == "opencv":
        return (
            f'<circle cx="{x:.1f}" cy="{y-4:.1f}" r="3" fill="none" stroke="#EF4444" stroke-width="1.4"/>'
            f'<circle cx="{x-3.8:.1f}" cy="{y+3:.1f}" r="3" fill="none" stroke="#22C55E" stroke-width="1.4"/>'
            f'<circle cx="{x+3.8:.1f}" cy="{y+3:.1f}" r="3" fill="none" stroke="#38BDF8" stroke-width="1.4"/>'
        )
    if kind in ("pandas", "numpy"):
        return (
            f'<rect x="{x-6.5:.1f}" y="{y-6.5:.1f}" width="13" height="13" rx="2.2" fill="none" stroke="{color}" stroke-width="1.3"/>'
            f'<line x1="{x-2.1:.1f}" y1="{y-6.5:.1f}" x2="{x-2.1:.1f}" y2="{y+6.5:.1f}" stroke="{color}" stroke-width="1"/>'
            f'<line x1="{x+2.1:.1f}" y1="{y-6.5:.1f}" x2="{x+2.1:.1f}" y2="{y+6.5:.1f}" stroke="{color}" stroke-width="1"/>'
            f'<line x1="{x-6.5:.1f}" y1="{y:.1f}" x2="{x+6.5:.1f}" y2="{y:.1f}" stroke="{color}" stroke-width="1"/>'
        )
    if kind == "vercel":
        return f'<polygon points="{x:.1f},{y-7:.1f} {x+8:.1f},{y+6.5:.1f} {x-8:.1f},{y+6.5:.1f}" fill="{color}"/>'
    if kind == "render":
        return (
            f'<rect x="{x-7:.1f}" y="{y-7:.1f}" width="14" height="14" rx="3.2" fill="none" stroke="{color}" stroke-width="1.3"/>'
            f'<circle cx="{x+2.2:.1f}" cy="{y-2.2:.1f}" r="2.2" fill="{color}"/>'
        )
    if kind == "git":
        return (
            f'<polygon points="{x:.1f},{y-8:.1f} {x+8:.1f},{y:.1f} {x:.1f},{y+8:.1f} {x-8:.1f},{y:.1f}" fill="none" stroke="{color}" stroke-width="1.3"/>'
            f'<circle cx="{x:.1f}" cy="{y-2.8:.1f}" r="1.6" fill="{color}"/>'
            f'<circle cx="{x:.1f}" cy="{y+3.2:.1f}" r="1.6" fill="{color}"/>'
            f'<line x1="{x:.1f}" y1="{y-2.8:.1f}" x2="{x:.1f}" y2="{y+3.2:.1f}" stroke="{color}" stroke-width="1.2"/>'
        )
    if kind == "github":
        return (
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7.5" fill="none" stroke="{color}" stroke-width="1.3"/>'
            f'<path d="M {x-2.8:.1f} {y+7:.1f} L {x-2.8:.1f} {y+2.8:.1f} C {x-5:.1f} {y+3.2:.1f} {x-5.5:.1f} {y+1.2:.1f} {x-5.5:.1f} {y+1.2:.1f} M {x+2.8:.1f} {y+7:.1f} L {x+2.8:.1f} {y+2.8:.1f}" fill="none" stroke="{color}" stroke-width="1.2"/>'
        )
    return (
        f'<polygon points="{x+4.8:.1f},{y-7.5:.1f} {x+4.8:.1f},{y+7.5:.1f} {x-5.5:.1f},{y:.1f}" fill="none" stroke="{color}" stroke-width="1.3"/>'
        f'<line x1="{x-5.5:.1f}" y1="{y-4.2:.1f}" x2="{x+4.8:.1f}" y2="{y+4.2:.1f}" stroke="{color}" stroke-width="1.2"/>'
        f'<line x1="{x-5.5:.1f}" y1="{y+4.2:.1f}" x2="{x+4.8:.1f}" y2="{y-4.2:.1f}" stroke="{color}" stroke-width="1.2"/>'
    )


# ==========================================
# 2. IMAGE LOADER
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
# 3. LIVE GITHUB TELEMETRY + REAL COMMITS PER PROJECT
# ==========================================
def github_headers():
    headers = {
        "User-Agent": "sarthak-prismatic-diamond-profile",
        "Accept": "application/vnd.github+json",
    }
    token = os.getenv("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    return headers


def fetch_json(url: str):
    req = urllib.request.Request(url, headers=github_headers())
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except Exception:
        return None


def fetch_repo_commit_count(owner: str, repo_name: str, branch: str = "") -> int:
    url = f"https://api.github.com/repos/{urllib.parse.quote(owner)}/{urllib.parse.quote(repo_name)}/commits?per_page=1"
    if branch:
        url += f"&sha={urllib.parse.quote(branch)}"
    req = urllib.request.Request(url, headers=github_headers())
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            link = resp.headers.get("Link", "")
            m = re.search(r'[?&]page=(\d+)>;\s*rel="last"', link)
            if m:
                return int(m.group(1))
            data = json.loads(resp.read().decode("utf-8"))
            return len(data) if isinstance(data, list) else 0
    except Exception:
        return 0


def get_github_stats():
    user = fetch_json(f"https://api.github.com/users/{USERNAME}") or {}
    repos = fetch_json(f"https://api.github.com/users/{USERNAME}/repos?per_page=100&sort=pushed") or []

    public_repos = user.get("public_repos", len(repos) or 13)
    followers = user.get("followers", 4)
    total_stars = sum(r.get("stargazers_count", 0) for r in repos if isinstance(r, dict))

    lang_counts = {}
    project_commits = []
    for r in repos:
        if not isinstance(r, dict):
            continue
        if r.get("language"):
            lang = r["language"]
            lang_counts[lang] = lang_counts.get(lang, 0) + 1

        name = r.get("name", "")
        # Skip forks and the profile README repo itself so only real projects show
        if r.get("fork") or name.lower() == USERNAME.lower():
            continue

        owner = (r.get("owner") or {}).get("login", USERNAME)
        branch = r.get("default_branch", "")
        commits = fetch_repo_commit_count(owner, name, branch)
        if commits > 0:
            project_commits.append((name, commits))

    if not lang_counts:
        lang_counts = {"Python": 5, "JavaScript": 4, "TypeScript": 2, "HTML": 1}

    total_lang = sum(lang_counts.values())
    top_langs = sorted(lang_counts.items(), key=lambda x: x[1], reverse=True)[:4]
    top_langs_pct = [(k, round(v / total_lang * 100, 1)) for k, v in top_langs]

    project_commits.sort(key=lambda x: x[1], reverse=True)
    total_commits = sum(c for _, c in project_commits)
    top_projects = project_commits[:5]

    if not top_projects:
        top_projects = [
            ("NutriTrack", 34),
            ("NEXRA", 28),
            ("ResumeIQ", 21),
            ("CanteenPro", 16),
            ("warehouse-damage-detection", 12),
        ]
        total_commits = sum(c for _, c in top_projects)

    updated_utc = datetime.datetime.now(datetime.timezone.utc).strftime("%d %b • %H:%M UTC")

    return {
        "repos": public_repos,
        "stars": total_stars,
        "followers": followers,
        "total_commits": total_commits,
        "top_langs": top_langs_pct,
        "top_projects": top_projects,
        "updated_utc": updated_utc,
    }


# ==========================================
# 4. HERO BANNER — CLEAN SHINY COLOR-CHANGING NAME
# ==========================================
def build_hero():
    flares = "\n    ".join(
        [
            diamond_flare(74, 48, 12, "2.4s", "0s", "#FFFFFF"),
            diamond_flare(172, 186, 9, "3.1s", "0.6s", "#BAE6FD"),
            diamond_flare(288, 38, 8, "2.7s", "1.1s", "#E0F2FE"),
            diamond_flare(616, 40, 8.5, "2.9s", "0.3s", "#F5D0FE"),
            diamond_flare(824, 52, 13, "2.6s", "0.8s", "#FFFFFF"),
            diamond_flare(746, 186, 9, "3.4s", "1.4s", "#BAE6FD"),
            diamond_flare(118, 124, 7, "3.2s", "1.7s", "#FFFFFF"),
            diamond_flare(790, 128, 7.5, "2.8s", "0.2s", "#E0F2FE"),
        ]
    )

    crystal_facets = """
    <polygon points="0,0 185,0 92,78 0,115" fill="#E0F2FE" fill-opacity="0.065" stroke="#BAE6FD" stroke-opacity="0.22" stroke-width="0.9"/>
    <polygon points="0,0 92,78 0,50" fill="#FFFFFF" fill-opacity="0.09"/>
    <polygon points="185,0 265,0 165,56 92,78" fill="#38BDF8" fill-opacity="0.055" stroke="#E0F2FE" stroke-opacity="0.16" stroke-width="0.8"/>
    <polygon points="0,115 92,78 128,156 0,224" fill="#C084FC" fill-opacity="0.045" stroke="#BAE6FD" stroke-opacity="0.14" stroke-width="0.8"/>
    <polygon points="0,224 128,156 238,224" fill="#E0F2FE" fill-opacity="0.06" stroke="#FFFFFF" stroke-opacity="0.18" stroke-width="0.8"/>

    <polygon points="900,0 715,0 808,78 900,115" fill="#E0F2FE" fill-opacity="0.065" stroke="#BAE6FD" stroke-opacity="0.22" stroke-width="0.9"/>
    <polygon points="900,0 808,78 900,50" fill="#FFFFFF" fill-opacity="0.09"/>
    <polygon points="715,0 635,0 735,56 808,78" fill="#38BDF8" fill-opacity="0.055" stroke="#E0F2FE" stroke-opacity="0.16" stroke-width="0.8"/>
    <polygon points="900,115 808,78 772,156 900,224" fill="#F472B6" fill-opacity="0.045" stroke="#BAE6FD" stroke-opacity="0.14" stroke-width="0.8"/>
    <polygon points="900,224 772,156 662,224" fill="#E0F2FE" fill-opacity="0.06" stroke="#FFFFFF" stroke-opacity="0.18" stroke-width="0.8"/>
    """

    svg = f"""<svg width="900" height="224" viewBox="0 0 900 224" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="heroBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#020409"/>
      <stop offset="50%" stop-color="#0A1428"/>
      <stop offset="100%" stop-color="#03060E"/>
    </linearGradient>

    <radialGradient id="diamondCore" cx="50%" cy="48%" r="54%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.20"/>
      <stop offset="35%" stop-color="#7DD3FC" stop-opacity="0.13"/>
      <stop offset="68%" stop-color="#A78BFA" stop-opacity="0.06"/>
      <stop offset="100%" stop-color="#020409" stop-opacity="0"/>
    </radialGradient>

    <linearGradient id="prismNameGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#FFFFFF">
        <animate attributeName="stop-color" values="#FFFFFF;#38BDF8;#C084FC;#F472B6;#FDE68A;#FFFFFF" dur="6s" repeatCount="indefinite"/>
      </stop>
      <stop offset="30%" stop-color="#BAE6FD">
        <animate attributeName="stop-color" values="#BAE6FD;#FFFFFF;#38BDF8;#C084FC;#F472B6;#BAE6FD" dur="6s" repeatCount="indefinite"/>
      </stop>
      <stop offset="65%" stop-color="#FFFFFF">
        <animate attributeName="stop-color" values="#FFFFFF;#E879F9;#FFFFFF;#38BDF8;#FFFFFF;#FFFFFF" dur="6s" repeatCount="indefinite"/>
      </stop>
      <stop offset="100%" stop-color="#7DD3FC">
        <animate attributeName="stop-color" values="#7DD3FC;#C084FC;#38BDF8;#FFFFFF;#F472B6;#7DD3FC" dur="6s" repeatCount="indefinite"/>
      </stop>
    </linearGradient>

    <linearGradient id="nameShineOverlay" x1="-30%" y1="0%" x2="0%" y2="0%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0"/>
      <stop offset="42%" stop-color="#FFFFFF" stop-opacity="0"/>
      <stop offset="50%" stop-color="#FFFFFF" stop-opacity="0.98"/>
      <stop offset="58%" stop-color="#FFFFFF" stop-opacity="0"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
      <animate attributeName="x1" values="-40%;110%" dur="3.0s" repeatCount="indefinite"/>
      <animate attributeName="x2" values="-10%;140%" dur="3.0s" repeatCount="indefinite"/>
    </linearGradient>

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

    <clipPath id="heroChamfer">
      <polygon points="28,3 872,3 897,28 897,196 872,221 28,221 3,196 3,28"/>
    </clipPath>
  </defs>

  <g clip-path="url(#heroChamfer)">
    <rect width="900" height="224" fill="url(#heroBg)"/>
    <rect width="900" height="224" fill="url(#diamondMesh)"/>
    <rect width="900" height="224" fill="url(#diamondCore)"/>
    {crystal_facets}

    <polygon points="-240,0 -30,0 -130,224 -340,224" fill="url(#prismBeam)">
      <animateTransform attributeName="transform" type="translate" values="0,0; 1420,0" dur="4.4s" repeatCount="indefinite"/>
    </polygon>

    {flares}

    <text x="450" y="114" text-anchor="middle" fill="url(#prismNameGrad)" filter="url(#nameGlow)" font-family="'Segoe UI', system-ui, sans-serif" font-size="58" font-weight="900" letter-spacing="7">{esc(FULL_NAME)}</text>
    <text x="450" y="114" text-anchor="middle" fill="url(#prismNameGrad)" stroke="#FFFFFF" stroke-opacity="0.38" stroke-width="0.9" font-family="'Segoe UI', system-ui, sans-serif" font-size="58" font-weight="900" letter-spacing="7">{esc(FULL_NAME)}</text>
    <text x="450" y="114" text-anchor="middle" fill="url(#nameShineOverlay)" font-family="'Segoe UI', system-ui, sans-serif" font-size="58" font-weight="900" letter-spacing="7">{esc(FULL_NAME)}</text>

    <line x1="200" y1="138" x2="700" y2="138" stroke="url(#diamondRim)" stroke-width="1.8" stroke-opacity="0.9"/>
    <text x="450" y="174" text-anchor="middle" fill="{PLATINUM}" font-family="Consolas, 'Fira Code', monospace" font-size="14" font-weight="800" letter-spacing="4">{esc(SUBTITLE)}</text>
  </g>

  <polygon points="28,3 872,3 897,28 897,196 872,221 28,221 3,196 3,28" fill="none" stroke="url(#diamondRim)" stroke-width="2.2"/>
  <polygon points="34,10 866,10 890,34 890,190 866,214 34,214 10,190 10,34" fill="none" stroke="#FFFFFF" stroke-opacity="0.22" stroke-width="0.9"/>
</svg>"""
    (ASSETS_DIR / "hero.svg").write_text(svg, encoding="utf-8")


# ==========================================
# 5. ABOUT ME — HUMAN WRITE-UP + CRYSTAL GLASS SHUTTER
# ==========================================
def build_about():
    real_uri = load_image_data_uri(
        ["real.jpeg", "real.jpg", "real.png", "real.webp", "IMG_7196_2.png", "IMG_7196.png"],
        target_size=400,
    )

    pills = [
        ("Final-Year B.E. Student", 40, 174),
        ("Full-Stack Web Apps", 226, 156),
        ("Applied AI & ML", 394, 134),
        ("DSA", 540, 68),
    ]
    pill_svg = "\n".join(
        f'<polygon points="{x+8},148 {x+w-8},148 {x+w},156 {x+w},170 {x+w-8},178 {x+8},178 {x},170 {x},156" fill="#0A1324" stroke="#BAE6FD" stroke-opacity="0.5" stroke-width="1.1"/>'
        f'<text x="{x + w/2}" y="167" text-anchor="middle" fill="{PLATINUM}" font-family="Consolas, monospace" font-size="11.5" font-weight="700">{esc(label)}</text>'
        for label, x, w in pills
    )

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
    <polygon points="0,0 140,0 60,72 0,90" fill="#E0F2FE" fill-opacity="0.05" stroke="#BAE6FD" stroke-opacity="0.14"/>
    <polygon points="900,268 780,268 850,200 900,175" fill="#7DD3FC" fill-opacity="0.06"/>

    <text x="40" y="52" fill="{WHITE}" font-family="'Segoe UI', system-ui, sans-serif" font-size="22" font-weight="900" letter-spacing="2.4">ABOUT ME</text>
    <line x1="40" y1="64" x2="245" y2="64" stroke="url(#abtRim)" stroke-width="2"/>

    <text x="40" y="98" fill="{PLATINUM}" font-family="'Segoe UI', system-ui, sans-serif" font-size="14.5">Hi, I'm Sarthak. I enjoy building full-stack web apps, clean Python</text>
    <text x="40" y="120" fill="{SILVER}" font-family="'Segoe UI', system-ui, sans-serif" font-size="14.5">backends, and practical AI &amp; computer vision tools people can actually use.</text>

    {pill_svg}

    <text x="40" y="222" fill="{DIAMOND}" font-family="Consolas, monospace" font-size="13" font-style="italic" font-weight="700">“{esc(MOTTO)}”</text>

    <polygon points="675,29 847,29 867,49 867,219 847,239 675,239 655,219 655,49" fill="#060B16" stroke="url(#abtRim)" stroke-width="2"/>

    <g clip-path="url(#portraitDiamond)">
      {photo_layer}
      <polygon points="560,36 620,36 565,232 505,232" fill="url(#photoGlint)">
        <animateTransform attributeName="transform" type="translate" values="0,0; 460,0" dur="3.4s" repeatCount="indefinite"/>
      </polygon>
{shutters_svg}
    </g>

    {diamond_flare(655, 49, 8.5, "2.8s", "0.2s")}
    {diamond_flare(867, 219, 8.5, "3.2s", "1.0s")}
  </g>

  <polygon points="22,3 878,3 897,22 897,246 878,265 22,265 3,246 3,22" fill="none" stroke="url(#abtRim)" stroke-opacity="0.72" stroke-width="1.6"/>
</svg>"""
    (ASSETS_DIR / "about.svg").write_text(svg, encoding="utf-8")


# ==========================================
# 6. PROJECTS SECTION HEADER + 4 LIVE WEBSITE CARDS
# ==========================================
def build_projects_header():
    svg = f"""<svg width="900" height="64" viewBox="0 0 900 64" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="projHeadRim" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0"/>
      <stop offset="30%" stop-color="#BAE6FD" stop-opacity="0.8"/>
      <stop offset="50%" stop-color="#FFFFFF" stop-opacity="1"/>
      <stop offset="70%" stop-color="#C084FC" stop-opacity="0.8"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <line x1="60" y1="32" x2="275" y2="32" stroke="url(#projHeadRim)" stroke-width="1.5"/>
  <line x1="625" y1="32" x2="840" y2="32" stroke="url(#projHeadRim)" stroke-width="1.5"/>
  <text x="450" y="39" text-anchor="middle" fill="{WHITE}" font-family="'Segoe UI', system-ui, sans-serif" font-size="21" font-weight="900" letter-spacing="3.2">MY WORKING PROJECTS</text>
  {diamond_flare(275, 32, 7.5, "2.8s", "0.2s")}
  {diamond_flare(625, 32, 7.5, "2.8s", "1.1s")}
</svg>"""
    (ASSETS_DIR / "projects-header.svg").write_text(svg, encoding="utf-8")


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
    <polygon points="340,0 440,0 440,74 390,46" fill="#E0F2FE" fill-opacity="0.075" stroke="#BAE6FD" stroke-opacity="0.22" stroke-width="0.8"/>
    <polygon points="390,46 440,0 440,42" fill="#FFFFFF" fill-opacity="0.09"/>

    <polygon points="-140,0 -40,0 -100,178 -200,178" fill="url(#pSheen{idx})">
      <animateTransform attributeName="transform" type="translate" values="0,0; 760,0" dur="4.6s" begin="{delay}" repeatCount="indefinite"/>
    </polygon>

    <rect x="24" y="3" width="142" height="3.2" fill="url(#pRim{idx})"/>

    <text x="24" y="39" fill="{WHITE}" font-family="'Segoe UI', system-ui, sans-serif" font-size="16.5" font-weight="900">{esc(p['title'])}</text>
    <text x="24" y="63" fill="{SILVER}" font-family="'Segoe UI', system-ui, sans-serif" font-size="12.5">{esc(p['desc1'])}</text>
    <text x="24" y="81" fill="{SILVER}" font-family="'Segoe UI', system-ui, sans-serif" font-size="12.5">{esc(p['desc2'])}</text>

    {''.join(tags_svg)}

    <circle cx="30" cy="149" r="4.8" fill="{p['lang_color']}"/>
    <text x="42" y="153" fill="{PLATINUM}" font-family="Consolas, monospace" font-size="11.5" font-weight="700">{esc(p['lang'])}</text>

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
# 7. TECH STACK — ZERO-OVERLAP HONEYCOMB CLUSTERS
# ==========================================
def hex_points(cx, cy, r):
    pts = []
    for k in range(6):
        ang = math.radians(60 * k - 30)
        pts.append(f"{cx + r * math.cos(ang):.1f},{cy + r * math.sin(ang):.1f}")
    return " ".join(pts)


def cluster_offsets(count: int):
    """True staggered honeycomb offsets (r_outer=40, dx=76, dy=68) -> zero overlaps."""
    dx = 76
    dy = 68
    if count == 4:
        return [
            (-dx * 0.75, -dy / 2),
            (dx * 0.25, -dy / 2),
            (-dx * 0.25, dy / 2),
            (dx * 0.75, dy / 2),
        ]
    if count == 5:
        return [
            (-dx, -dy / 2),
            (0, -dy / 2),
            (dx, -dy / 2),
            (-dx / 2, dy / 2),
            (dx / 2, dy / 2),
        ]
    if count == 6:
        return [
            (-dx * 1.25, -dy / 2),
            (-dx * 0.25, -dy / 2),
            (dx * 0.75, -dy / 2),
            (-dx * 0.75, dy / 2),
            (dx * 0.25, dy / 2),
            (dx * 1.25, dy / 2),
        ]
    # 7 items: classic 2-3-2 honeycomb rosette
    return [
        (-dx / 2, -dy),
        (dx / 2, -dy),
        (-dx, 0),
        (0, 0),
        (dx, 0),
        (-dx / 2, dy),
        (dx / 2, dy),
    ]


def build_tech_honeycomb():
    r_outer = 40
    r_inner = 35
    clusters_svg = []

    for c_idx, cluster in enumerate(DOMAIN_CLUSTERS):
        cx0 = cluster["cx"]
        cy0 = cluster["cy"]
        label_y = cluster["label_y"]
        accent = cluster["accent"]
        items = cluster["items"]
        offsets = cluster_offsets(len(items))

        # Clean pill well above the topmost hexagon tip
        label_w = max(136, len(cluster["title"]) * 8 + 26)
        clusters_svg.append(
            f'  <rect x="{cx0 - label_w/2:.1f}" y="{label_y}" width="{label_w}" height="24" rx="12" fill="#0A1324" stroke="{accent}" stroke-opacity="0.7" stroke-width="1.2"/>'
            f'  <text x="{cx0}" y="{label_y + 16}" text-anchor="middle" fill="{WHITE}" font-family="Consolas, monospace" font-size="10.5" font-weight="800" letter-spacing="1.4">{esc(cluster["title"])}</text>'
        )

        for i, ((name, logo_kind, color), (ox, oy)) in enumerate(zip(items, offsets)):
            hx = cx0 + ox
            hy = cy0 + oy
            delay = round(c_idx * 0.45 + i * 0.2, 2)
            p_out = hex_points(hx, hy, r_outer)
            p_in = hex_points(hx, hy, r_inner)
            font_sz = 8.2 if len(name) >= 10 else (9.2 if len(name) >= 8 else 10.2)
            logo_svg = render_tech_logo(logo_kind, hx, hy - 9, color)

            clusters_svg.append(
                f"""  <g>
    <polygon points="{p_out}" fill="#091222" stroke="#283A56" stroke-width="1.6">
      <animate attributeName="stroke" values="#24344D;#FFFFFF;{accent};#24344D" keyTimes="0;0.22;0.48;1" dur="4.4s" begin="{delay}s" repeatCount="indefinite"/>
    </polygon>
    <polygon points="{p_in}" fill="url(#hexCrystal)" stroke="#FFFFFF" stroke-opacity="0.18" stroke-width="0.9"/>
    {logo_svg}
    <text x="{hx:.1f}" y="{hy + 15.5:.1f}" text-anchor="middle" fill="{WHITE}" font-family="Consolas, 'Fira Code', monospace" font-size="{font_sz}" font-weight="700">{esc(name)}</text>
  </g>"""
            )

    svg = f"""<svg width="900" height="610" viewBox="0 0 900 610" xmlns="http://www.w3.org/2000/svg">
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
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.85"/>
      <stop offset="50%" stop-color="#7DD3FC" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="#E879F9" stop-opacity="0.85"/>
    </linearGradient>
    <clipPath id="hexChamfer">
      <polygon points="22,3 878,3 897,22 897,588 878,607 22,607 3,588 3,22"/>
    </clipPath>
  </defs>

  <g clip-path="url(#hexChamfer)">
    <rect width="900" height="610" fill="url(#hexBg)"/>
    <polygon points="0,0 130,0 55,65 0,95" fill="#E0F2FE" fill-opacity="0.06" stroke="#BAE6FD" stroke-opacity="0.16"/>
    <polygon points="900,0 770,0 845,65 900,95" fill="#E0F2FE" fill-opacity="0.06" stroke="#BAE6FD" stroke-opacity="0.16"/>

    <!-- Subtle Row Divider Line -->
    <line x1="60" y1="358" x2="840" y2="358" stroke="#BAE6FD" stroke-opacity="0.14" stroke-dasharray="4,6"/>

    <!-- Main Section Header -->
    <text x="450" y="42" text-anchor="middle" fill="{WHITE}" font-family="'Segoe UI', system-ui, sans-serif" font-size="21" font-weight="900" letter-spacing="4">TECH STACK</text>
    <line x1="300" y1="55" x2="600" y2="55" stroke="url(#hexRim)" stroke-width="1.8"/>

    {diamond_flare(68, 48, 8.5, "2.8s", "0.2s")}
    {diamond_flare(832, 48, 8.5, "3.2s", "0.9s")}
    {diamond_flare(68, 574, 7, "3.4s", "0.6s", "#BAE6FD")}
    {diamond_flare(832, 574, 7, "2.9s", "1.3s", "#F5D0FE")}

    <!-- 5 Zero-Overlap Honeycomb Clusters -->
{''.join(clusters_svg)}
  </g>

  <polygon points="22,3 878,3 897,22 897,588 878,607 22,607 3,588 3,22" fill="none" stroke="url(#hexRim)" stroke-opacity="0.65" stroke-width="1.6"/>
</svg>"""
    (ASSETS_DIR / "tech-stack.svg").write_text(svg, encoding="utf-8")


# ==========================================
# 8. GITHUB STATS + LIVE PROJECT COMMITS + DIAMOND FUT CARD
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

    # Top 5 Projects Commit Breakdown Bars
    commit_colors = ["#38BDF8", "#34D399", "#C084FC", "#FACC15", "#F472B6"]
    top_projects = stats["top_projects"]
    max_commits = max((c for _, c in top_projects), default=1) or 1
    total_commits = stats["total_commits"] or 1

    commit_rows_svg = []
    for i, (repo_name, c_count) in enumerate(top_projects):
        y = 240 + i * 24
        short_name = repo_name if len(repo_name) <= 21 else repo_name[:19] + ".."
        pct = round((c_count / total_commits) * 100, 1)
        bar_w = max(16, int((c_count / max_commits) * 262))
        col = commit_colors[i % len(commit_colors)]
        commit_rows_svg.append(
            f'<circle cx="288" cy="{y - 4}" r="3.5" fill="{col}"/>'
            f'<text x="299" y="{y}" fill="{WHITE}" font-family="Consolas, monospace" font-size="11" font-weight="700">{esc(short_name)}</text>'
            f'<rect x="462" y="{y - 8}" width="262" height="8" rx="4" fill="#131E34"/>'
            f'<rect x="462" y="{y - 8}" width="{bar_w}" height="8" rx="4" fill="{col}"/>'
            f'<text x="856" y="{y}" text-anchor="end" fill="{DIAMOND}" font-family="Consolas, monospace" font-size="10.5" font-weight="700">{c_count} commits ({pct}%)</text>'
        )

    shield_path = (
        "M 134 20 C 176 20, 210 31, 238 44 L 238 248 "
        "C 238 282, 186 308, 134 324 C 82 308, 30 282, 30 248 "
        "L 30 44 C 58 31, 92 20, 134 20 Z"
    )

    svg = f"""<svg width="900" height="378" viewBox="0 0 900 378" xmlns="http://www.w3.org/2000/svg">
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
    <clipPath id="dashChamfer">
      <polygon points="22,3 878,3 897,22 897,356 878,375 22,375 3,356 3,22"/>
    </clipPath>
    <clipPath id="shieldClip">
      <path d="{shield_path}"/>
    </clipPath>
    <clipPath id="cartoonClip">
      <rect x="108" y="48" width="114" height="120" rx="14"/>
    </clipPath>
  </defs>

  <g clip-path="url(#dashChamfer)">
    <rect width="900" height="378" fill="{BG}"/>

    <!-- LEFT: DIAMOND FUT PLAYER CARD (VERTICALLY CENTERED) -->
    <g transform="translate(0, 16)">
      <g clip-path="url(#shieldClip)">
        <path d="{shield_path}" fill="url(#shieldBg)"/>
        <polygon points="134,20 238,118 134,218 30,118" fill="#FFFFFF" fill-opacity="0.065" stroke="#BAE6FD" stroke-opacity="0.18"/>
        <polygon points="134,118 238,218 134,324 30,218" fill="#38BDF8" fill-opacity="0.055"/>
        <polygon points="30,44 134,20 134,118" fill="#FFFFFF" fill-opacity="0.07"/>

        <text x="69" y="84" text-anchor="middle" fill="url(#shieldBorder)" font-family="'Segoe UI', system-ui, sans-serif" font-size="35" font-weight="900">92</text>
        <text x="69" y="103" text-anchor="middle" fill="{WHITE}" font-family="Consolas, monospace" font-size="11.5" font-weight="800">AI/SDE</text>
        <line x1="46" y1="113" x2="92" y2="113" stroke="#FFFFFF" stroke-opacity="0.45"/>

        <rect x="52" y="122" width="34" height="6.5" rx="1" fill="#FF9933"/>
        <rect x="52" y="128.5" width="34" height="6.5" fill="#FFFFFF"/>
        <rect x="52" y="135" width="34" height="6.5" rx="1" fill="#138808"/>
        <circle cx="69" cy="131.7" r="2.2" fill="#1D4ED8"/>

        <rect x="106" y="46" width="118" height="124" rx="15" fill="#080D18" stroke="url(#shieldBorder)" stroke-width="2"/>
        {cartoon_layer}

        <line x1="44" y1="181" x2="224" y2="181" stroke="url(#shieldBorder)" stroke-opacity="0.8"/>
        <text x="134" y="203" text-anchor="middle" fill="{WHITE}" font-family="'Segoe UI', system-ui, sans-serif" font-size="17" font-weight="900" letter-spacing="2.2">{esc(CARD_NAME)}</text>
        <line x1="44" y1="213" x2="224" y2="213" stroke="url(#shieldBorder)" stroke-opacity="0.6"/>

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
        <text x="172" y="288" fill="{DIAMOND}" font-family="Consolas, monospace" font-size="12" font-weight="700">DSA</text>

        <polygon points="-90,18 -5,18 -80,332 -165,332" fill="url(#cardSheen)">
          <animateTransform attributeName="transform" type="translate" values="0,0; 450,0" dur="3.6s" repeatCount="indefinite"/>
        </polygon>
      </g>
      <path d="{shield_path}" fill="none" stroke="url(#shieldBorder)" stroke-width="2.6"/>
      {diamond_flare(226, 42, 9.5, "2.5s", "0.2s")}
      {diamond_flare(40, 260, 8, "3.1s", "1.1s", "#BAE6FD")}
    </g>

    <!-- TOP-MIDDLE: LIVE GITHUB STATS -->
    <rect x="264" y="22" width="298" height="148" rx="14" fill="{CARD_BG}" stroke="#BAE6FD" stroke-opacity="0.32"/>
    <text x="282" y="48" fill="{WHITE}" font-family="'Segoe UI', system-ui, sans-serif" font-size="13.5" font-weight="900" letter-spacing="1.6">GITHUB STATS</text>

    <rect x="282" y="62" width="126" height="44" rx="9" fill="{CARD_INNER}" stroke="{BORDER}"/>
    <text x="294" y="81" fill="{MUTED}" font-family="Consolas, monospace" font-size="10">PUBLIC REPOS</text>
    <text x="294" y="99" fill="{WHITE}" font-family="'Segoe UI', sans-serif" font-size="17" font-weight="900">{stats['repos']}</text>

    <rect x="418" y="62" width="126" height="44" rx="9" fill="{CARD_INNER}" stroke="{BORDER}"/>
    <text x="430" y="81" fill="{MUTED}" font-family="Consolas, monospace" font-size="10">PROJECT COMMITS</text>
    <text x="430" y="99" fill="{DIAMOND}" font-family="'Segoe UI', sans-serif" font-size="17" font-weight="900">{stats['total_commits']}</text>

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

    <!-- BOTTOM-RIGHT: LIVE PROJECT COMMITS BREAKDOWN -->
    <rect x="264" y="184" width="612" height="170" rx="14" fill="{CARD_BG}" stroke="#BAE6FD" stroke-opacity="0.32"/>
    <text x="284" y="210" fill="{WHITE}" font-family="'Segoe UI', system-ui, sans-serif" font-size="13.5" font-weight="900" letter-spacing="1.6">PROJECT COMMITS</text>
    <circle cx="718" cy="206" r="3.5" fill="{LIVE}">
      <animate attributeName="opacity" values="1;0.2;1" dur="1.5s" repeatCount="indefinite"/>
    </circle>
    <text x="856" y="210" text-anchor="end" fill="{DIAMOND}" font-family="Consolas, monospace" font-size="10">Synced {esc(stats['updated_utc'])}</text>
    <line x1="284" y1="220" x2="856" y2="220" stroke="{BORDER}"/>

    {''.join(commit_rows_svg)}
  </g>

  <polygon points="22,3 878,3 897,22 897,356 878,375 22,375 3,356 3,22" fill="none" stroke="url(#shieldBorder)" stroke-opacity="0.65" stroke-width="1.6"/>
</svg>"""
    (ASSETS_DIR / "stats-dashboard.svg").write_text(svg, encoding="utf-8")


# ==========================================
# 9. FOOTER — DAILY QUOTE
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
    build_projects_header()
    build_project_cards()
    build_tech_honeycomb()
    build_stats_dashboard(stats)
    build_footer()
    print("✓ Zero-overlap Tech Stack & Live Project Commits SVGs generated!")