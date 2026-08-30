"""Content data — skills, tools, talks, interviews, process steps, gallery."""

from dataclasses import dataclass, field


@dataclass
class Skill:
    name: str
    category: str  # "design" | "technology" | "art"
    proficiency: float
    years_used: int = 0


@dataclass
class Tool:
    name: str
    category: str  # "software" | "hardware" | "language" | "framework"
    expertise: str  # "learning" | "proficient" | "expert" | "master"
    url: str = ""


@dataclass
class Entry:
    year: int
    month: int | None
    title: str
    description: str = ""
    links: list[dict] = field(default_factory=list)
    featured: str = ""
    category: str = ""
    tools: list[str] = field(default_factory=list)


@dataclass
class ProcessStep:
    number: str
    title: str
    description: str
    ascii_art: str = ""


@dataclass
class GalleryItem:
    id: str
    title: str
    thumbnail: str
    category: list[str] = field(default_factory=list)
    year: int = 0
    description: str = ""
    featured: bool = False
    link: str = ""
    tools: list[str] = field(default_factory=list)


# ── Skills Matrix ──────────────────────────────────────────────

skills: list[Skill] = [
    Skill("Motion Design", "design", 0.85, 6),
    Skill("UX & Product Design", "design", 0.75, 5),
    Skill("Visual Design", "design", 0.9, 8),
    Skill("Sound Design", "design", 0.7, 4),
    Skill("3D & CGI", "design", 0.8, 5),
    Skill("Unreal Engine", "technology", 0.75, 3),
    Skill("Rhino & Grasshopper", "technology", 0.7, 4),
    Skill("WebGPU & WASM", "technology", 0.8, 3),
    Skill("Three.js & WebGL", "technology", 0.85, 5),
    Skill("Hardware & Sensors", "technology", 0.65, 3),
    Skill("Creative Coding", "technology", 0.9, 8),
    Skill("Art Direction", "art", 0.85, 6),
    Skill("Filmmaking", "art", 0.8, 5),
    Skill("Lighting Design", "art", 0.75, 4),
    Skill("Digital Fabrication", "art", 0.6, 2),
    Skill("Illustration", "art", 0.7, 6),
]

# ── Tools / Stack ───────────────────────────────────────────────

tools: list[Tool] = [
    Tool("Unreal Engine 5", "software", "proficient", "https://unrealengine.com"),
    Tool("Rhino 3D", "software", "proficient"),
    Tool("Blender", "software", "expert"),
    Tool("Cinema 4D", "software", "proficient"),
    Tool("After Effects", "software", "expert"),
    Tool("DaVinci Resolve", "software", "proficient"),
    Tool("Figma", "software", "expert"),
    Tool("Ableton Live", "software", "proficient"),
    Tool("TouchDesigner", "software", "learning"),
    Tool("TypeScript", "language", "expert"),
    Tool("Python", "language", "proficient"),
    Tool("Rust", "language", "learning"),
    Tool("GLSL/WGSL", "language", "proficient"),
    Tool("C++", "language", "learning"),
    Tool("Three.js", "framework", "expert"),
    Tool("SvelteKit", "framework", "expert"),
    Tool("React", "framework", "proficient"),
    Tool("WebGPU", "framework", "proficient"),
    Tool("Arduino", "hardware", "proficient"),
    Tool("Raspberry Pi", "hardware", "proficient"),
    Tool("ARRI / RED Cameras", "hardware", "proficient"),
]

# ── Works Feed Entries ──────────────────────────────────────────

feed_entries: list[Entry] = [
    Entry(2025, 12, "typewriter that doesn't delete, or can't go back",
          links=[{"label": "try here", "url": "https://clean-writer.vercel.app"}],
          featured="gold", category="tool"),
    Entry(2025, 12, "AR b-boy filter",
          links=[{"label": "link", "url": "https://bboy-filter.vercel.app"}],
          featured="pink", category="AR/XR"),
    Entry(2026, 1, "FYOA: Find your own answer",
          links=[{"label": "link", "url": "https://perplexica.stussysenik.com"}],
          featured="cloud", category="music"),
    Entry(2026, 1, "spinning wheel AR face filter lottery",
          links=[{"label": "try here", "url": "https://spinning-wheel-filter.vercel.app"}],
          featured="ocean", category="AR/XR"),
    Entry(2026, 1, "mymind.com clone",
          links=[{"label": "personal software", "url": "https://curate-your-own-network.stussysenik.com"}],
          featured="orange", category="personal software"),
    Entry(2025, 2, "DVD corner video animation",
          links=[{"label": "link", "url": "https://dvd-video-animation.vercel.app"}],
          category="art"),
    Entry(2025, 12, "uyr-problem",
          links=[{"label": "cooking", "url": "https://reflex-untangle-your-problem.onrender.com/"}],
          featured="cloud", category="tool"),
    Entry(2025, 12, "infinite checklist",
          links=[{"label": "todo", "url": "https://infinite-checklist.vercel.app"}],
          category="tool"),
    Entry(2024, 11, "PH-213 - Electricity, Current and Magnetism concepts viz",
          links=[{"label": "https", "url": "https://ph213.vercel.app"}],
          featured="electric-green", category="science"),
    Entry(2025, 12, "ARE YOU HAVING A CREATIVE BLOCK?",
          links=[{"label": "link", "url": "https://creative-block.vercel.app"}],
          featured="ocean", category="art"),
    Entry(2024, 10, "@WAVELENGTH RADIO",
          links=[{"label": "link", "url": "https://wavelength-radio.vercel.app"}],
          featured="cloud", category="music DJ"),
]

# ── Talks ───────────────────────────────────────────────────────

talks: list[Entry] = []

# ── Interviews ──────────────────────────────────────────────────

interviews: list[Entry] = []

# ── Process Steps ───────────────────────────────────────────────

process_steps: list[ProcessStep] = [
    ProcessStep(
        "01", "Research & Discovery",
        "Deep dive into the problem space. Understand constraints, audit existing solutions, identify opportunities.",
    ),
    ProcessStep(
        "02", "Prototype & Explore",
        "Rapid iteration through code sketches, visual experiments, and technical proof-of-concepts.",
    ),
    ProcessStep(
        "03", "Refine & Polish",
        "Transform rough prototypes into production-ready artifacts. Details matter.",
    ),
    ProcessStep(
        "04", "Ship & Document",
        "Deploy to the world. Write about the journey. Share the source.",
    ),
]

# ── Gallery Items ───────────────────────────────────────────────

gallery_items: list[GalleryItem] = [
    GalleryItem("threejs", "Three.js", "/gallery/threejs.jpg", ["technology"], 2010, featured=True),
    GalleryItem("under-neon", "Under Neon Lights", "/gallery/neon.jpg", ["film", "art"], 2017, featured=True),
    GalleryItem("3d-comic", "3D Comic", "/gallery/comic.jpg", ["technology", "art"], 2020),
    GalleryItem("model-viewer", "<model-viewer>", "/gallery/model-viewer.jpg", ["technology"], 2018),
    GalleryItem("crystal", "Crystal", "/gallery/crystal.jpg", ["art", "technology"], 2017),
    GalleryItem("obsolidian", "Obsolidian", "/gallery/obsolidian.jpg", ["technology"], 2020),
]
