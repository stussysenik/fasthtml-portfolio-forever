"""Profile / bio data."""

from dataclasses import dataclass, field


@dataclass
class Profile:
    name: str
    taglines: list[dict] = field(default_factory=list)
    short_bio: str = ""
    long_bio: str = ""
    interests: list[str] = field(default_factory=list)
    location: str = ""
    available: bool = True
    email: str = ""
    edition: str = "01"
    created_date: str = ""


profile = Profile(
    name="Stüssy Senik",
    taglines=[
        {"lang": "de", "text": "R&D Experience Design Engineer"},
        {"lang": "ja", "text": "クリエイティブ・テクノロジスト"},
    ],
    short_bio="",
    long_bio=(
        "I'm a formally trained Software Engineer turned Artist & self-taught Designer "
        "with over 8 years of experience crafting delight through impactful interfaces, "
        "experiences & artifacts.\n\n"
        "My practice focuses on the application of computational techniques as a tool "
        "to augment the design & art direction process. I'm a creator at heart & I'm "
        "deeply passionate about:\n\n"
        "a) Building platforms & systems that enable creation, encourage tinkering "
        "while empowering businesses and individual creators\n\n"
        "b) Designing novel, effective interactive experiences that challenge the status quo"
    ),
    interests=[],
    location="NYC / Prague",
    available=True,
    email="itsmxzou@gmail.com",
    edition="01",
    created_date="January 2026",
)

site_config = {
    "name": profile.name,
    "title": "Portfolio Forever",
    "tagline": profile.taglines[0]["text"] if profile.taglines else "",
}

social_links = [
    {"label": "soundcloud", "url": "https://on.soundcloud.com/b7PpyyqCuScmugtNZc"},
    {"label": "imdb", "url": "https://www.imdb.com/name/nm14502866/"},
    {"label": "github", "url": "https://github.com/stussysenik"},
    {"label": "linkedin", "url": "https://www.linkedin.com/in/mxzou"},
    {"label": "instagram", "url": "https://instagram.com/mx.zou"},
    {"label": "x", "url": "https://x.com/mx_zou"},
    {"label": "are.na", "url": "https://www.are.na/stussy-senik"},
    {"label": "email", "url": f"mailto:{profile.email}"},
]
