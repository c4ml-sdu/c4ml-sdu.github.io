#!/usr/bin/env python3
"""Merge the OdenseNLP member profiles and the ADIN Lab team list into a
single people database for the C4ML site."""

import re
from pathlib import Path

import yaml
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
ONLP = ROOT / "odensenlp.github.io"
ADIN = ROOT / "adinlab.github.io"
OUT = ROOT / "c4ml" / "_data" / "people.yml"
PEOPLE_IMG = ROOT / "c4ml" / "assets" / "images" / "people"

SECTION_ORDER = [
    "Faculty",
    "Postdocs & research staff",
    "PhD students",
    "MSc students",
    "Visiting researchers & collaborators",
]


def clean_bio(text):
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text or "")
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n\s*\n+", "\n\n", text)
    return text.strip()


def parse_member(path):
    raw = path.read_text(encoding="utf-8")
    _, front, body = raw.split("---", 2)
    meta = yaml.safe_load(front)
    return meta, clean_bio(body)


def copy_image(src, name):
    PEOPLE_IMG.mkdir(parents=True, exist_ok=True)
    if not src.exists():
        return ""
    target = PEOPLE_IMG / (Path(name).stem + ".webp")
    image = Image.open(src)
    image.thumbnail((800, 800), Image.LANCZOS)
    if image.mode not in ("RGB", "RGBA"):
        image = image.convert("RGB")
    image.save(target, "WEBP", quality=82, method=6)
    return f"/assets/images/people/{target.name}"


def onlp_people():
    people = []
    for path in sorted((ONLP / "_members").glob("*.md")):
        meta, bio = parse_member(path)
        image = Path(meta.get("image", "")).name
        if image:
            image = copy_image(ONLP / "assets" / "images" / "members" / image, image)
        role = meta.get("role", "Researcher").replace(" | ", " · ")
        if meta.get("name") == "Peter Schneider-Kamp":
            role = "Full Professor · Head of OdenseNLP"
        if role.startswith("Former"):
            continue
        section = "PhD students"
        if "Professor" in role:
            section = "Faculty"
        elif "Postdoc" in role:
            section = "Postdocs & research staff"
        elif role.startswith("MSc"):
            section = "MSc students"
        elif role.startswith("Guest"):
            section = "Visiting researchers & collaborators"
        people.append({
            "name": meta["name"],
            "role": role,
            "section": section,
            "affiliation": meta.get("affiliation", ""),
            "email": meta.get("email", ""),
            "image": image,
            "bio": bio,
            "areas": [a.replace("Dederated", "Federated") for a in (meta.get("research_areas", []) or [])],
            "links": {
                key: meta[key]
                for key in ("webpage", "github", "scholar", "linkedin", "orcid")
                if meta.get(key)
            },
        })
    return people


ADIN_IMAGE_NAMES = {
    "MelihKandemir.jpg": "melih-kandemir.jpg",
    "MarcoChiarandini.jpg": "marco-chiarandini.jpg",
    "MertCelikok.jpg": "mustafa-mert-celikok.jpg",
    "SaiGanesh.jpg": "sai-ganesh-nagarajan.jpg",
    "JacobEgebjerg.jpg": "jacob-egebjerg.jpg",
    "SivaPrasannaMaddila.jpg": "siva-sri-prasanna-maddila.jpg",
    "MagnusBoock.jpg": "magnus-boock.jpg",
    "RobinFaier.jpg": "robin-faier.jpg",
    "AskMadsen.jpg": "ask-madsen.jpg",
    "EmmaHovmand.jpg": "emma-hovmand.jpg",
    "ArghyaBhowmik.jpg": "arghya-bhowmik.jpg",
    "GokberkCinbis.jpg": "gokberk-cinbis.jpg",
    "SilviaTolu.jpg": "silvia-tolu.jpg",
    "AbdullahAkgul.jpeg": "abdullah-akgul.jpeg",
    "BaharehTasdighi.png": "bahareh-tasdighi.png",
    "GulcinBaykalCan.png": "gulcin-baykal-can.png",
    "ManuelHaussmann.jpg": "manuel-haussmann.jpg",
    "NicklasWerge.jpg": "nicklas-werge.jpg",
    "YiShanWu.jpg": "yi-shan-wu.jpg",
}

ADIN_PEOPLE = [
    {
        "name": "Melih Kandemir",
        "role": "Professor · Head of the Centre and ADIN Lab",
        "section": "Faculty",
        "image": "MelihKandemir.jpg",
        "bio": "Works on reliable uncertainty quantification, probabilistic deep learning, and reinforcement learning, with a focus on agents that continue to adapt in non-stationary environments.",
        "areas": ["Uncertainty quantification", "Reinforcement learning", "Probabilistic ML"],
        "email": "kandemir@imada.sdu.dk",
        "links": {
            "webpage": "https://melihkandemir.github.io/",
            "scholar": "https://scholar.google.com/citations?user=Jxm1UeYAAAAJ",
            "linkedin": "https://www.linkedin.com/in/melih-kandemir-64681a16",
            "orcid": "https://orcid.org/0000-0001-6293-3656",
        },
    },
    {
        "name": "Marco Chiarandini",
        "role": "Associate Professor",
        "section": "Faculty",
        "image": "MarcoChiarandini.jpg",
        "bio": "Works on combinatorial optimization, metaheuristics, and the experimental analysis of algorithms, with applications in scheduling, healthcare, and traffic.",
        "areas": ["Optimization", "Metaheuristics", "Applied ML"],
        "email": "marco@imada.sdu.dk",
        "links": {
            "webpage": "https://imada.sdu.dk/u/marco/",
            "scholar": "https://scholar.google.com/citations?user=RUfo3KoAAAAJ",
            "orcid": "https://orcid.org/0000-0002-6136-8496",
        },
    },
    {
        "name": "Mustafa Mert Çelikok",
        "role": "Assistant Professor",
        "section": "Faculty",
        "image": "MertCelikok.jpg",
        "bio": "Works on interactive machine learning, theory-of-mind models, and multi-agent reinforcement learning for human–AI collaboration.",
        "areas": ["Human–AI interaction", "Multi-agent RL", "Bayesian RL"],
        "email": "celikok@imada.sdu.dk",
        "links": {
            "webpage": "https://mmcelikok.github.io/",
            "scholar": "https://scholar.google.com/citations?user=_8yxhlMAAAAJ",
        },
    },
    {
        "name": "Sai Ganesh Nagarajan",
        "role": "Assistant Professor",
        "section": "Faculty",
        "image": "SaiGanesh.jpg",
        "bio": "Works on the theory of machine learning, including game-theoretic attribution, optimization, and decision-making under uncertainty.",
        "areas": ["Learning theory", "Game theory", "Attribution"],
        "email": "sgnagarajan@imada.sdu.dk",
        "links": {
            "webpage": "https://sites.google.com/view/sgnagarajan/home",
            "scholar": "https://scholar.google.com/citations?user=VoaosL4AAAAJ",
        },
    },
    {
        "name": "Jacob Egebjerg",
        "role": "Postdoc",
        "section": "Postdocs & research staff",
        "image": "JacobEgebjerg.jpg",
        "bio": "Works on reinforcement learning and sequential decision-making.",
        "areas": ["Reinforcement learning", "Sequential decision-making"],
        "email": "jegebjerg@imada.sdu.dk",
        "links": {"scholar": "https://scholar.google.com/citations?user=0K-7XMAAAAAJ"},
    },
    {
        "name": "Siva Sri Prasanna Maddila",
        "role": "Postdoc",
        "section": "Postdocs & research staff",
        "image": "SivaPrasannaMaddila.jpg",
        "email": "maddila@imada.sdu.dk",
        "areas": ["Reinforcement learning", "Game theory"],
        "links": {
            "webpage": "https://prasannamaddila.github.io/",
            "scholar": "https://scholar.google.com/citations?user=DgGgfB8AAAAJ",
            "linkedin": "https://www.linkedin.com/in/prasanna-maddila/",
            "orcid": "https://orcid.org/0000-0003-0049-1746",
        },
    },
    {
        "name": "Magnus Boock",
        "role": "PhD Student",
        "section": "PhD students",
        "image": "MagnusBoock.jpg",
        "bio": "Works on reinforcement learning and model-based decision-making.",
        "areas": ["Reinforcement learning", "Planning"],
        "email": "magn@sdu.dk",
        "links": {
            "scholar": "https://scholar.google.com/citations?user=9itaTnQAAAAJ",
            "linkedin": "https://www.linkedin.com/in/magnus-boock/",
        },
    },
    {
        "name": "Robin Faier",
        "role": "PhD Student",
        "section": "PhD students",
        "image": "RobinFaier.jpg",
        "areas": ["Machine learning"],
        "email": "faier@imada.sdu.dk",
        "links": {"webpage": "https://github.com/Robin1853", "linkedin": "https://www.linkedin.com/in/robin-faier"},
    },
    {
        "name": "Emma Christine Lei Hovmand",
        "role": "PhD Student at DTU, with Arghya Bhowmik",
        "section": "PhD students",
        "image": "EmmaHovmand.jpg",
        "bio": "PhD student at DTU working with Arghya Bhowmik on machine learning for materials science.",
        "areas": ["AI for materials", "Machine learning"],
        "links": {"webpage": "https://orbit.dtu.dk/en/persons/emma-christine-lei-hovmand/"},
    },
    {
        "name": "Ask Madsen",
        "role": "MSc Student",
        "section": "MSc students",
        "image": "AskMadsen.jpg",
        "areas": ["Machine learning"],
        "email": "asmad20@student.sdu.dk",
    },
    {
        "name": "Arghya Bhowmik",
        "role": "Associate Professor at DTU",
        "section": "Visiting researchers & collaborators",
        "image": "ArghyaBhowmik.jpg",
        "areas": ["AI for materials", "Machine learning"],
        "links": {
            "webpage": "https://orbit.dtu.dk/en/persons/arghya-bhowmik/",
            "scholar": "https://scholar.google.com/citations?user=TT2zoC8AAAAJ",
        },
    },
    {
        "name": "Gökberk Cinbiş",
        "role": "Associate Professor at METU",
        "section": "Visiting researchers & collaborators",
        "image": "GokberkCinbis.jpg",
        "areas": ["Computer vision", "Machine learning"],
        "links": {
            "webpage": "https://user.ceng.metu.edu.tr/~gcinbis/",
            "scholar": "https://scholar.google.com.tr/citations?user=Za7uka8AAAAJ",
        },
    },
    {
        "name": "Silvia Tolu",
        "role": "Associate Professor at DTU",
        "section": "Visiting researchers & collaborators",
        "image": "SilviaTolu.jpg",
        "areas": ["Neurorobotics", "Machine learning"],
        "links": {
            "webpage": "https://orbit.dtu.dk/en/persons/silvia-tolu/",
            "scholar": "https://scholar.google.com/citations?user=ITsafnMAAAAJ",
        },
    },
]

def adin_people():
    result = []
    for person in ADIN_PEOPLE:
        item = dict(person)
        raw = item.pop("image", "")
        item["image"] = copy_image(ADIN / "assets/img/team/new" / raw, ADIN_IMAGE_NAMES.get(raw, raw))
        item.setdefault("email", "")
        item.setdefault("affiliation", "University of Southern Denmark (SDU)")
        item.setdefault("bio", "")
        item.setdefault("areas", [])
        item.setdefault("links", {})
        result.append(item)
    return result


def main():
    people = onlp_people() + adin_people()
    order = {section: index for index, section in enumerate(SECTION_ORDER)}
    faculty_order = {
        "Melih Kandemir": 0,
        "Peter Schneider-Kamp": 1,
        "Lukas Galke Poech": 2,
    }
    people.sort(key=lambda p: (order.get(p["section"], 99),
                               faculty_order.get(p["name"], 10),
                               p["name"].split()[-1].lower()))
    data = {"sections": []}
    for section in SECTION_ORDER:
        members = [p for p in people if p["section"] == section]
        if members:
            data["sections"].append({"title": section, "members": members})
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", encoding="utf-8") as handle:
        handle.write("# Generated by tools/build_people.py from the two source sites.\n")
        yaml.safe_dump(data, handle, allow_unicode=True, sort_keys=False, width=1000)
    print(f"Wrote {len(people)} people to {OUT}")


if __name__ == "__main__":
    main()
