"""Works / projects data."""

from dataclasses import dataclass, field
from typing import Literal


WorkEmbed = Literal["iframe", "launch"]


@dataclass
class WorkMedia:
    type: Literal["image", "video"]
    src: str
    caption: str = ""
    poster: str = ""


@dataclass
class Work:
    slug: str
    title: str
    url: str
    category: str = ""
    embed: WorkEmbed = "iframe"
    allow: str = ""
    one_liner: str = ""
    statement: str = ""
    research: str = ""
    materials: list[str] = field(default_factory=list)
    impact: str = ""
    media: list[WorkMedia] = field(default_factory=list)
    viewport: int = 0
    hidden: bool = False


works: list[Work] = [
    Work(
        slug="fyoa",
        title="FYOA: Find your own answer",
        category="personal software",
        url="https://guest.perplexica.stussysenik.com",
        embed="iframe",
        statement=(
            'A self-hosted answer engine: ask a question, get a sourced, synthesized '
            'answer instead of ten blue links. "Find your own answer" reframes search '
            "as a dialogue you own end to end — from the index to the model — rather "
            "than something rented from an ad-driven engine."
        ),
        research=(
            "Built on Perplexica / SearXNG. Explores privacy-respecting, self-hosted "
            "retrieval-augmented search: keeping the retrieval layer and the model under "
            "your own roof so the answer — and the data behind it — stays yours."
        ),
        materials=["RAG", "SearXNG", "Perplexica", "Self-hosted LLM"],
    ),
    Work(
        slug="byoa",
        title="BYOA: Build your own algorithm",
        category="personal software",
        url="https://curate-your-own-network.stussysenik.com/guest",
        embed="iframe",
        statement=(
            "A personal curation engine where saving is the algorithm. Instead of an "
            "opaque feed deciding what you see, you build the signal by hand — every "
            "save, tag, and space is an act of authorship over your own attention."
        ),
        research=(
            'Explores curation-as-authorship and the shift from recommendation feeds '
            "to self-directed discovery — a \"second brain\" in the lineage of mymind "
            "and tools-for-thought."
        ),
        materials=[
            "Next.js",
            "TypeScript",
            "Supabase (Postgres + Storage)",
            "Tailwind CSS",
            "Browser extension",
        ],
        hidden=True,
    ),
    Work(
        slug="ph213",
        title="PH-213 physics course visualizations",
        url="https://ph213.vercel.app",
        category="science",
        embed="iframe",
        statement=(
            "Interactive visualizations for an electricity, current, and magnetism "
            "course — waves, fields, and circuits you can grab and tune."
        ),
        research=(
            "Learning through manipulation: turning textbook equations into live, "
            "parameter-driven simulations that build intuition faster than static diagrams."
        ),
        materials=["React", "Canvas", "Vercel"],
    ),
    Work(
        slug="untangle-your-problem",
        title="Untangle your problem",
        url="https://reflex-untangle-your-problem.onrender.com/",
        category="tool",
        embed="iframe",
        statement=(
            "Dump your tangled stream of consciousness; get back a calm, ordered "
            "menu of next actions."
        ),
        research=(
            'Externalizing cognition — using an LLM to convert anxious, unstructured '
            '"brain dumps" into a small, executable plan.'
        ),
        materials=["LLM", "Reflex (Python)", "Render"],
    ),
    Work(
        slug="checklisting",
        title="checklisting..",
        url="https://infinite-checklist.vercel.app",
        category="tool",
        embed="iframe",
        statement=(
            "An endless checklist with one gesture — double-tap anywhere to add. "
            "Stripped to the single act of capturing a thought before it escapes."
        ),
        research=(
            "Minimal-friction capture: how removing every step except the one that "
            "matters changes whether a tool actually gets used."
        ),
        materials=["React", "localStorage", "Vercel"],
    ),
    Work(
        slug="clean-typewriter",
        title="clean typewriter",
        url="https://clean-writer.vercel.app",
        category="tool",
        embed="iframe",
        statement=(
            "A writing surface with no backspace and no undo — every keystroke is final. "
            "By removing the escape hatch, drafting becomes momentum instead of endless "
            "self-editing."
        ),
        research=(
            "A study in friction-as-feature and the tyranny of the blank page — how "
            "removing a single affordance (delete) can reshape behaviour."
        ),
        materials=["Next.js", "TypeScript", "Tailwind CSS", "Vercel"],
    ),
    Work(
        slug="ipod-emulator",
        title="iPod emulator",
        url="https://ipod-music.vercel.app/3d",
        category="tool",
        embed="iframe",
        statement=(
            "A fully themeable iPod you can re-skin, re-shape, and export as an image. "
            "It treats a dead object of consumer nostalgia as a canvas."
        ),
        research=(
            "Explores skeuomorphism and interface nostalgia: why the click-wheel still "
            "feels good, and what we gave up when software stopped having texture."
        ),
        materials=["React", "Canvas / SVG", "Vercel"],
    ),
    Work(
        slug="ar-dance-game-filter",
        title="AR dance game filter",
        url="https://bboy-filter.vercel.app",
        category="AR/XR",
        embed="iframe",
        allow="camera; microphone",
        statement=(
            "A webcam AR filter that turns your body into the controller for a b-boy "
            "dance game. Movement becomes input; the screen rewards you for getting loose."
        ),
        research=(
            "Real-time pose estimation in the browser — exploring embodied, "
            "camera-as-controller play."
        ),
        materials=["MediaPipe", "TensorFlow.js", "WebGL / Three.js", "Vercel"],
        hidden=True,
    ),
    Work(
        slug="spinning-wheel-filter",
        title="Spinning wheel AR filter",
        url="https://spinning-wheel-filter.vercel.app",
        category="AR/XR",
        embed="iframe",
        allow="camera; microphone",
        statement=(
            "A face-tracking AR lottery — a wheel of fortune spun by your expressions. "
            "A small, silly ritual that makes randomness feel personal."
        ),
        research=(
            "Face-mesh tracking and playful chance: turning the webcam into a stage "
            "for micro-moments of delight."
        ),
        materials=["MediaPipe Face Mesh", "Canvas", "Vercel"],
        hidden=True,
    ),
    Work(
        slug="creative-block",
        title="creative block flashcard",
        url="https://creative-block.vercel.app",
        category="art",
        embed="iframe",
        statement=(
            "A single deadpan flashcard for when you're stuck: "
            '"9/10 humans recommend taking a 💩." '
            "Permission to step away, delivered with a straight face."
        ),
        research=(
            "Humour as a creative-unblocking tool — the incubation effect, where "
            "stepping away (and laughing) does more than grinding."
        ),
        materials=["React", "Vercel"],
    ),
    Work(
        slug="dvd-corner-classic",
        title="DVD corner classic",
        url="https://dvd-video-animation.vercel.app",
        category="art",
        embed="iframe",
        statement=(
            "The bouncing DVD logo, faithfully recreated — and the collective hope "
            "that it lands perfectly in the corner. An ode to ambient, accidental suspense."
        ),
        research=(
            "A study in nostalgia and emergent anticipation: how a screensaver became "
            "a shared cultural waiting game."
        ),
        materials=["Canvas", "Vercel"],
    ),
    Work(
        slug="wavelength-radio",
        title="@WAVELENGTH RADIO",
        url="https://wavelength-radio.vercel.app",
        category="music DJ",
        embed="iframe",
        allow="autoplay",
        statement=(
            "An online radio station and visual mixtape — a tracklist, a fortune-cookie "
            "ticker, and a map, broadcasting a mood. A love letter to college radio."
        ),
        research=(
            "Curated listening as authorship: building atmosphere and identity through "
            "sequence, in the lineage of college and pirate radio."
        ),
        materials=["React", "Web Audio API", "Vercel"],
    ),
]

visible_works = [w for w in works if not w.hidden]
