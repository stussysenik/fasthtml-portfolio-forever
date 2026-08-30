"""CV / resume data."""

from dataclasses import dataclass, field
from typing import Optional


@dataclass
class CVEntry:
    id: str
    type: str  # "work" | "education" | "award" | "publication" | "project"
    title: str
    organization: str = ""
    location: str = ""
    start_date: str = ""
    end_date: str = ""
    description: str = ""
    highlights: list[str] = field(default_factory=list)
    tools: list[str] = field(default_factory=list)
    collaborators: list[str] = field(default_factory=list)
    url: str = ""
    wikipedia: str = ""


@dataclass
class PersonSchema:
    name: str
    job_title: str
    url: str
    same_as: list[str] = field(default_factory=list)
    work_experience: list[CVEntry] = field(default_factory=list)
    education: list[CVEntry] = field(default_factory=list)
    awards: list[CVEntry] = field(default_factory=list)
    languages: list[dict] = field(default_factory=list)
    summary: str = ""


cv_data = PersonSchema(
    name='MENGXUAN "SENIK" ZOU',
    job_title="DevEx & Experience Design Engineer",
    url="https://www.stussysenik.com",
    same_as=[
        "https://github.com/stussysenik",
        "https://www.linkedin.com/in/mxzou",
        "https://instagram.com/mx.zou",
        "https://www.imdb.com/name/nm14502866/",
        "https://mengxuanzou.com",
        "https://mxzou.com",
    ],
    work_experience=[
        CVEntry(
            id="exp-1",
            type="work",
            title="AI/ML Growth Product Design Engineer",
            organization="Attendu",
            location="Prague, Czechia",
            start_date="2026-02",
            end_date="present",
            description=(
                "Shipping production-ready B2B features for high-trust coding scenarios; "
                "contributed to product reaching #1 Product of the Day on Product Hunt (Sep 2025)"
            ),
            highlights=[
                "Rapid-building production-ready software for B2B high-trust, risk, safety and resilience coding scenarios",
                "T-shaped development spanning QA assurance and product ownership",
                "Setting leadership in the Czech market for parallel agent development and DevOps",
            ],
            tools=["TypeScript", "SvelteKit", "AI/ML", "DevOps"],
        ),
        CVEntry(
            id="exp-2",
            type="work",
            title="Growth Hacker",
            organization="@WAVELENGTH RADIO",
            location="New York, United States",
            start_date="2024-09",
            end_date="present",
            description=(
                "Founded and grew a global radio community platform inspired by "
                "Virgil Abloh's legacy, producing pocket-sized audio experiences"
            ),
            highlights=[
                "Built wavelengthradio.media — a global site for radio community listeners",
                'Produced "digital Letters" — a series of pocket-sized audio experiences tunneling past, present, and future',
            ],
            url="https://www.wavelengthradio.media",
        ),
        CVEntry(
            id="exp-3",
            type="work",
            title="Business Development Translator",
            organization="Dahua Technology",
            location="Budapest, Hungary",
            start_date="2025-10",
            end_date="2026-02",
            description=(
                "Managed bilingual communication (Chinese to Czech) for 100+ attendees "
                "at a B2B event covering AI/ML camera monitoring and chip technology advancements"
            ),
            highlights=[
                "Facilitated smooth cross-cultural communication for B2B camera monitoring systems and AI/ML technology presentations",
            ],
        ),
        CVEntry(
            id="exp-4",
            type="work",
            title="Simultaneous Translator",
            organization="RIWAY International",
            location="Singapore",
            start_date="2021-01",
            end_date="2022-03",
            description=(
                "Simultaneously translated multi-day conference events (500+ attendees) "
                "across English, Chinese, and Czech — covering medical, business, and negotiation topics"
            ),
            highlights=[
                "Translated several multi-day conferences with 500+ attendees across EN/ZH/CZ",
                "Covered medical health, business sales, and negotiation subject matter",
            ],
        ),
        CVEntry(
            id="exp-5",
            type="work",
            title="Project Program Coordinator",
            organization="Flip Makers",
            location="Remote",
            start_date="2020-03",
            end_date="2021-03",
            description=(
                "Led a remote global team of designers and developers in response to "
                "COVID-19, polishing and redesigning NGO brand identities"
            ),
            highlights=[
                "Coordinated a global remote team of designers/developers during COVID-19",
                "Redesigned multiple NGO brand identities to support economic recovery",
            ],
        ),
        CVEntry(
            id="exp-6",
            type="work",
            title="Junior Frontend Software Engineer",
            organization="Attendu",
            location="Prague, Czechia",
            start_date="2019-05",
            end_date="2019-08",
            description=(
                "Built responsive event platforms for IKEA and Vodafone using Vue.js, "
                "serving internal team-building programmes"
            ),
            highlights=[
                "Worked with clients like IKEA and Vodafone on custom event website solutions",
                "Delivered responsive web design, Vue.js development, REST API integration, and content management",
            ],
            tools=["Vue.js", "REST API", "Postman", "CSS"],
        ),
        CVEntry(
            id="exp-7",
            type="work",
            title="Steadicam Operator & Location Scout",
            organization="IMAGE.IN / EU-funded (OPU)",
            location="Prague, Czechia",
            start_date="2018-12",
            end_date="2019-05",
            description=(
                "Contributed to a UNICEF-funded humanitarian filmmaking project teaching "
                "audio-visual skills to children from migrant backgrounds in Czechia"
            ),
            highlights=[
                "Taught beginner filmmaking skills to children from migrant backgrounds",
                "Operated steadicam and scouted locations for EU-funded productions",
            ],
        ),
    ],
    education=[
        CVEntry(
            id="edu-1",
            type="education",
            title="Computer Engineering + Interdisciplinary Arts",
            organization="The Cooper Union for the Advancement of Science and Art",
            location="New York, NY",
            start_date="2022-09",
            end_date="2025-05",
            description=(
                "Dropped out junior year to self-learn advanced computer science topics — "
                "deep learning, computer vision, and systems engineering"
            ),
            url="https://cooper.edu",
            wikipedia="https://en.wikipedia.org/wiki/Cooper_Union",
        ),
        CVEntry(
            id="edu-2",
            type="education",
            title="AAS, Film Production & Creative Management",
            organization="Academy of Performing Arts in Prague (FAMU)",
            location="Prague, Czechia",
            start_date="2021-07",
            end_date="2022-07",
            description=(
                "Film production and creative management at one of the oldest film schools in Europe"
            ),
            url="https://www.famu.cz/en/",
            wikipedia="https://en.wikipedia.org/wiki/Film_and_TV_School_of_the_Academy_of_Performing_Arts_in_Prague",
        ),
        CVEntry(
            id="edu-3",
            type="education",
            title="High School Diploma, Liberal Arts",
            organization="Northfield Mount Hermon",
            location="Gill, MA",
            start_date="2019-08",
            end_date="2021-05",
            url="https://www.nmhschool.org",
            wikipedia="https://en.wikipedia.org/wiki/Northfield_Mount_Hermon_School",
        ),
        CVEntry(
            id="edu-4",
            type="education",
            title="High School Diploma, Liberal Arts",
            organization="Gymnázium Altis",
            location="Prague, Czechia",
            start_date="2015-09",
            end_date="2019-06",
            url="https://altis.cz",
        ),
    ],
)
