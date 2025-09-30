import streamlit as st
from pathlib import Path
import base64

# Page config
st.set_page_config(
    page_title="Ahmad Musleh - Portfolio",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded",
)

# CSS
st.markdown(
    """
    <style>
      .block-container p { margin-bottom: 0.35rem; }
      .block-container li { margin-bottom: 0.25rem; }

      /* Sidebar portrait: square crop with slight top focus */
      [data-testid="stSidebar"] img {
        width: 100% !important;
        aspect-ratio: 1 / 1;
        object-fit: cover;
        object-position: 50% 18%;
        border-radius: 12px;
      }

      .am-hero-title {
        text-align: center;
        font-size: 2.15rem;
        line-height: 1.15;
        margin: 0;
      }
      .am-hero-sub {
        text-align: center;
        margin-top: 0px;
        margin-bottom: 0;
      }

      .am-title {
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 12px;
        margin: 0;
      }
      .am-title h3 { margin: 0; }

      .am-caption {
        text-align: center;
        font-size: 0.95rem;
        opacity: 0.8;
        margin-top: -8px;
      }

      .am-gap-sm { height: 10px; }
      .am-gap-md { height: 18px; }

      /* Better spacing for About section */
      .about p { 
        margin: 0.65rem 0 1.0rem 0; 
        line-height: 1.55;
      }
      .about ul { 
        margin-top: 0.35rem; 
        margin-bottom: 0.9rem;
      }
    </style>
    """,
    unsafe_allow_html=True,
)

# Paths
ROOT = Path(__file__).parent.resolve()
ASSETS = ROOT / "assets"
ASSETS.mkdir(exist_ok=True)

def first_existing(paths: list[str]) -> Path | None:
    """Return first existing file from a list; looks in assets/ if path is relative."""
    for p in paths:
        pp = Path(p)
        if not pp.is_absolute():
            pp = ASSETS / p
        if pp.exists() and pp.is_file():
            return pp
    return None

# UI helpers
def hero(title: str, subtitle: str = ""):
    st.markdown(f"<h1 class='am-hero-title'>{title}</h1>", unsafe_allow_html=True)
    if subtitle:
        st.markdown(f"<p class='am-hero-sub'>{subtitle}</p>", unsafe_allow_html=True)
    st.divider()

def section_header_center(title: str, subtitle: str = ""):
    st.markdown(f"<h3 style='text-align:center'>{title}</h3>", unsafe_allow_html=True)
    if subtitle:
        st.markdown(f"<p class='am-caption'>{subtitle}</p>", unsafe_allow_html=True)
    st.divider()

def bullets(title: str, items: list[str]):
    if title:
        st.markdown(f"**{title}**")
    if items:
        st.markdown("\n".join([f"- {i}" for i in items]))

def show_video(path: Path | None):
    if path and path.exists():
        st.video(str(path))

def show_image(path: Path | None, use_col_width=True):
    if path and path.exists():
        st.image(str(path), use_column_width=use_col_width)

def inline_logo_title(title: str, subtitle: str, logo_path: Path | None, logo_url: str | None, add_divider: bool = True):
    src = None
    if logo_path and logo_path.exists():
        b64 = base64.b64encode(logo_path.read_bytes()).decode("utf-8")
        src = f"data:image/png;base64,{b64}"
    elif logo_url:
        src = logo_url
    html = "<div class='am-title'>"
    if src:
        html += f"<img src='{src}' alt='logo' style='height:36px'/>"
    html += f"<h3>{title}</h3></div>"
    st.markdown(html, unsafe_allow_html=True)
    if subtitle:
        st.markdown(f"<div style='text-align:center;margin-top:4px'>{subtitle}</div>", unsafe_allow_html=True)
    if add_divider:
        st.divider()

def framed_title(title: str, subtitle: str = ""):
    st.markdown("<hr style='margin:6px 0'/>", unsafe_allow_html=True)
    st.markdown(f"<h3 style='text-align:center;margin:6px 0'>{title}</h3>", unsafe_allow_html=True)
    st.markdown("<hr style='margin:6px 0'/>", unsafe_allow_html=True)
    if subtitle:
        st.markdown(f"<p class='am-caption' style='margin-top:6px'>{subtitle}</p>", unsafe_allow_html=True)

def framed_logo_title(title: str, subtitle: str, logo_path: Path | None, logo_url: str | None):
    st.markdown("<hr style='margin:6px 0'/>", unsafe_allow_html=True)
    inline_logo_title(title, subtitle, logo_path=logo_path, logo_url=logo_url, add_divider=False)
    st.markdown("<hr style='margin:6px 0'/>", unsafe_allow_html=True)

# Sidebar
profile_img = first_existing(["profile.jpg", "profile.png", "ahmad.jpg", "ahmad.png"]) \
              or Path("/mnt/data/IMG_5203.JPG")
if profile_img and profile_img.exists():
    st.sidebar.image(str(profile_img), use_column_width=True, caption="Ahmad Musleh")
else:
    st.sidebar.image("https://avatars.githubusercontent.com/u/000000?v=4",
                     caption="Ahmad Musleh", use_column_width=True)

st.sidebar.markdown("Hashemite University: Data Science & AI")
st.sidebar.divider()
st.sidebar.markdown("**What’s inside**")
st.sidebar.write("- CARLA: Graduation Project")
st.sidebar.write("- DDoS: Research Paper")
st.sidebar.write("- Mock Interview Project")
st.sidebar.write("- HR Automation using n8n")

# Hero
hero("Ahmad Musleh - Portfolio", "Hands-on projects across different areas")

# ===== Project 1 — Sim2Real Drive (CARLA)
carla_logo = first_existing(["carla_logo.png"])
carla_logo_url = "https://raw.githubusercontent.com/carla-simulator/carla/master/Docs/img/carla-logo.png"
cover_img = first_existing(["carla_cover.png"])
final_video = first_existing(["final_drive.mp4"]) or Path("/mnt/data/video5970021536625597249.mp4")

inline_logo_title(
    "Sim2Real Drive: Imitation Learning using CARLA",
    "Teach a car to drive by imitating an expert in CARLA, then test it in new towns and weather.",
    logo_path=carla_logo,
    logo_url=carla_logo_url,
    add_divider=True,
)

text_col, media_col = st.columns([1.2, 0.8], vertical_alignment="top")
with text_col:
    st.markdown("**Problem**")
    st.write(
        "City driving is hard and risky to test in the real world. We needed a safe way to collect many examples "
        "and train a driver model that still works in new places and conditions. "
        "That’s why we used the CARLA simulator — to gather data safely and reproduce many scenarios "
        "(different towns, weather, and time of day) under full control."
    )
    st.markdown("<div class='am-gap-sm'></div>", unsafe_allow_html=True)
    bullets("How it works", [
        "Record an expert’s driving in CARLA — the camera view plus the actions (steer, throttle, brake).",
        "Train a model to imitate that behavior: given a short sequence of images, predict the next steering and speed.",
        "Add helpful signals (semantic segmentation, traffic-light state, speed, and a high-level command: left/right/straight) so the model understands the scene and intended maneuver.",
        "Evaluate in a different town and under varied weather (day/night, rain, fog) to measure generalization."
    ])
    bullets("What we built", [
        "A consistent frame pack: RGB + semantic segmentation + speed + traffic-light + high-level command.",
        "Chunked BSON in MongoDB/GridFS for fast streaming during training.",
        "Fusion model: ResNet50 backbone + a temporal layer; outputs steer/throttle/brake.",
        "Evaluation scripts to spawn routes and score success vs. crashes across towns/weathers."
    ])
    bullets("Tech stack", ["CARLA • Python • PyTorch (ResNet50 + temporal) • MongoDB/GridFS • Pandas"])
    bullets("Impact / Results", [
        "Trained on Town01; evaluated on Town02 with different weather/time.",
        "Stable driving on training town; promising generalization on unseen town.",
        "End-to-end pipeline from data collection → storage → training → evaluation."
    ])
with media_col:
    show_image(cover_img)

st.markdown("---")
st.markdown("**Demo video**")
st.caption("This video shows our final model tested across multiple scenarios (different towns, weather, and times of day).")
show_video(final_video)

# ===== Project 2 — DDoS (Research Paper)
st.markdown("---")
PAPER_TITLE = "Compact and Effective: Lightweight Machine Learning Models for DDoS Attack Detection"
section_header_center(PAPER_TITLE, "Published research paper")

st.markdown("**Goal**")
st.write(
    "Detect different types of DDoS attacks quickly using models that are small and easy to run. "
    "We focus on using a few of the most useful measurements (features) instead of using everything."
)

st.markdown("<div class='am-gap-md'></div>", unsafe_allow_html=True)
st.markdown("**What we did**")
st.markdown(
    """
1. **Start with data:** We used the CICDDoS2019 dataset. It records network traffic and labels whether it’s benign or a type of DDoS attack.  
2. **Clean the data:** We removed broken/invalid columns and kept only numeric fields that actually change.  
3. **Pick only the useful signals:** We tried three ways to find the most informative features:  
   - *ANOVA* (finds features that separate classes well),  
   - *Pearson correlation* (removes redundant, highly correlated features),  
   - *SHAP* (tells us which features a model really uses).  
   We also tested the **intersection** of these selectors to build very small feature sets (12, 8, and 7 features).  
4. **Train simple models:** Decision Tree, Random Forest, AdaBoost, and XGBoost. No heavy tuning; the idea is to keep it fast and practical.  
5. **Check that it generalizes:** We used 5-fold cross-validation to estimate performance reliably.
"""
)

st.markdown("<div class='am-gap-md'></div>", unsafe_allow_html=True)
st.markdown("**What this means in practice**")
st.write(
    "Instead of feeding the model with 70+ measurements for every network flow, we keep only a handful of the most "
    "important ones. This makes training and prediction faster, uses less memory, and is easier to deploy in real systems "
    "— while keeping accuracy almost the same."
)

st.markdown("<div class='am-gap-md'></div>", unsafe_allow_html=True)
st.markdown("**Results (multi-class accuracy)**")
st.markdown(
    """
- All ~70 features: **~96.5–96.8%** (RF/XGB).  
- Top-20 features (ANOVA/Pearson): **~96.4–96.6%** (almost the same as the full set).  
- Intersection-12 features: **~95–96%** (DT ~95.1%, RF ~95.2%, XGB ~95.9%).  
- Intersection-8 features: **~95%** (DT/RF ~95.1–95.2%, XGB ~95.8–95.9%).  
- Intersection-7 features: **~93–94%** (still strong, with a tiny footprint).
"""
)

st.markdown("<div class='am-gap-md'></div>", unsafe_allow_html=True)
st.markdown("**Paper link**")
paper_path = first_existing(["ddos_paper.pdf"]) or Path("/mnt/data/conference-template-a4--rev06.pdf")
if paper_path and paper_path.exists():
    st.download_button(
        label="Open paper (PDF)",
        data=paper_path.read_bytes(),
        file_name=paper_path.name,
        mime="application/pdf",
    )

# No extra rule here to avoid double line before Mock
st.markdown("<div class='am-gap-md'></div>", unsafe_allow_html=True)

# ===== Project 3 — Mock Interview Project (double rule)
framed_title("Mock Interview Project")

st.write(
    "Practice real interviews tailored to the roles you apply to. The app pulls job posts from a local database, "
    "extracts keywords with NLTK, and uses an LLM (Ollama `mistral`) to generate questions in English or Arabic. "
    "You answer each question and receive concise feedback with a score out of 10. All questions, answers, and "
    "feedback are saved to SQLite for later review or export."
)

st.markdown("**How it works**")
st.markdown(
    """
1. **Job posts:** load from SQLite and group by field (Data Science / Mobile / Game).  
2. **Keywords:** extract the most relevant terms from real descriptions using NLTK tokenization + stopwords.  
3. **Question generation:** use Ollama (`mistral`) to create the exact number of questions, in **English or Arabic**, and style (**technical / soft / mixed**).  
4. **Answer & score:** you write the answer; the app returns succinct feedback and a **score /10**.  
5. **Store & export:** save question, answer, feedback, and score in SQLite; export a summary when needed.
"""
)

col1, col2 = st.columns([1, 1])
with col1:
    bullets("Key features", [
        "Bilingual questions (English/Arabic) with exact count.",
        "Technical, soft, or mixed styles.",
        "Per-question feedback + numeric score.",
        "Persistent history in SQLite; export-ready."
    ])
with col2:
    bullets("Tech stack", [
        "Streamlit UI",
        "SQLite for job posts & interview history",
        "NLTK for keyword extraction",
        "Ollama (`mistral`) for question & feedback generation"
    ])

demo_vid_mock = first_existing(["mock_demo.mp4"])
if demo_vid_mock:
    st.markdown("**Demo video**")
    show_video(demo_vid_mock)

# ===== Project 4 — HR Automation using n8n
n8n_logo = first_existing(["n8n_logo.png"])
n8n_logo_url = "https://raw.githubusercontent.com/n8n-io/n8n/master/assets/n8n-logo.png"

framed_logo_title(
    "HR Automation using n8n",
    "",
    logo_path=n8n_logo,
    logo_url=n8n_logo_url,
)

st.write(
    "n8n is an open-source workflow automation tool with a node-based editor. "
    "It lets you connect services (Gmail, Google Sheets, Slack, HTTP, databases, and AI models), "
    "define triggers and conditional logic, and run end-to-end automations in the cloud or locally (Docker) with low code. "
    "In this project I used n8n to automate HR email screening so that incoming applications are processed consistently and fast."
)

st.markdown("**Flow**")
st.markdown(
    """
1. **Fetch emails:** pull candidate emails from Gmail.  
2. **Extract attachments:** parse PDF résumés to structured text.  
3. **Classify with LLM:** prompt-driven scoring (fit / no-fit + reason and next step).  
4. **Branch:** Switch node routes to **accept** or **decline**.  
5. **Log:** write candidate, email, score, and decision to **Google Sheets**.  
6. **Respond:** send personalized accept/decline email from Gmail.
"""
)

bullets("Why it helps", [
    "Reduce time-to-screen: automatic filtering & summarization turn inbox triage into a one-click step.",
    "Lower miss rate: consistent criteria via prompts instead of ad-hoc manual sorting.",
    "Full traceability: every decision logged to Google Sheets for tracking, audits, and reporting.",
    "Easy roll-out: runs in cloud or local Docker; prompts are tweakable per job family in minutes.",
    "Beyond HR: the same pattern automates sales inboxes, support tickets, vendor onboarding, finance approvals, and more."
])

st.write(
    "Automation scales well with n8n—small workflows can quickly become reliable internal tools with clear logs and simple maintenance."
)

st.markdown("---")
st.markdown("**Demo video**")
n8n_video = first_existing(["n8n_demo.mp4"])
show_video(n8n_video)  # no caption

# ===== About & Contact
section_header_center("About Ahmad")

st.markdown(
    """
<div class="about">
  <p><strong>Data Science &amp; AI graduate (Hashemite University, GPA 3.51, 2025).</strong></p>
  <p>Built practical projects across different areas: Sim2Real autonomous driving with CARLA, DDoS detection (paper accepted for oral presentation at Cyber-AI 2025), HR automation with n8n, and a Mock Interview generator.</p>
  <p>Founded Aïdea student team (80+ members). AI &amp; Automation Intern at AppTrainers (Feb–May 2025). Alum of Correlation One program (Nov 2024–Mar 2025).</p>
</div>
""",
    unsafe_allow_html=True,
)

st.markdown("<div class='am-gap-md'></div>", unsafe_allow_html=True)

c1, c2 = st.columns([1, 1])
with c1:
    st.markdown("**Core skills**")
    st.write(
        "Python · SQL · TensorFlow · PyTorch · LLMs (Prompting, Fine-Tuning, RAG) · "
        "Data Engineering (Hadoop, Spark, Airflow) · Databases (MySQL, MongoDB)"
    )
with c2:
    st.markdown("**Contact**")
    st.write("Email: sartawiahmad90@gmail.com")
    st.write("Phone (JO): +962 7 7984 3054")
    st.write("LinkedIn: https://www.linkedin.com/in/ahmadmusleh")

