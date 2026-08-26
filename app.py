import time
import html
import streamlit as st

from src.agents.agents import (
    build_search_agent,
    build_reader_agent,
    writer_chain,
    critic_chain,
)

st.set_page_config(
    page_title="ResearchAgent",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ============================================================
# UI STYLING
# ============================================================

st.markdown(
    r'''
<style>
.stApp {
    background:
        radial-gradient(circle at 8% 8%, rgba(14,165,233,.13), transparent 27%),
        radial-gradient(circle at 92% 90%, rgba(124,58,237,.13), transparent 30%),
        #07111f;
    color: #e8eef7;
}

.block-container {
    max-width: 1280px;
    padding-top: 2rem;
    padding-bottom: 4rem;
}

#MainMenu, footer, header { visibility: hidden; }

/* Hero */
.hero { text-align:center; padding:1rem 0 1.5rem; }
.eyebrow {
    color:#38bdf8;
    font-size:.72rem;
    font-weight:800;
    letter-spacing:.22em;
    text-transform:uppercase;
}
.hero-title {
    color:#f8fafc;
    font-size:clamp(2.8rem,6vw,5rem);
    font-weight:850;
    line-height:1;
    letter-spacing:-.055em;
    margin:.45rem 0 .8rem;
}
.hero-title span { color:#38bdf8; }
.hero-subtitle {
    max-width:760px;
    margin:auto;
    color:#9fb0c5;
    font-size:1rem;
    line-height:1.7;
}

/* Containers */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background:rgba(10,23,41,.78);
    border:1px solid rgba(148,163,184,.17) !important;
    border-radius:18px !important;
}

/* Input */
div[data-testid="stTextInput"] label {
    color:#38bdf8 !important;
    font-size:.72rem !important;
    font-weight:800 !important;
    letter-spacing:.13em !important;
    text-transform:uppercase !important;
}
div[data-testid="stTextInput"] input {
    background:#101d31 !important;
    color:#f8fafc !important;
    -webkit-text-fill-color:#f8fafc !important;
    caret-color:#38bdf8 !important;
    border:1px solid #3b4b63 !important;
    border-radius:12px !important;
    min-height:48px !important;
    font-size:1rem !important;
}
div[data-testid="stTextInput"] input:focus {
    background:#111f35 !important;
    color:#fff !important;
    -webkit-text-fill-color:#fff !important;
    border-color:#38bdf8 !important;
    box-shadow:0 0 0 3px rgba(56,189,248,.12) !important;
}
div[data-testid="stTextInput"] input::placeholder {
    color:#71829a !important;
    opacity:1 !important;
}

/* Buttons */
div.stButton > button,
div[data-testid="stDownloadButton"] button {
    border-radius:11px !important;
    font-weight:700 !important;
    min-height:44px !important;
}
div.stButton > button[kind="primary"] {
    border:0 !important;
    background:linear-gradient(135deg,#0ea5e9,#7c3aed) !important;
    color:#fff !important;
    box-shadow:0 8px 24px rgba(14,165,233,.15);
}
div.stButton > button[kind="primary"]:hover {
    transform:translateY(-1px);
    box-shadow:0 12px 30px rgba(56,189,248,.24);
}
div.stButton > button:not([kind="primary"]) {
    background:#0d1a2d !important;
    color:#dce7f5 !important;
    border:1px solid #24344c !important;
    text-align:left !important;
}
div.stButton > button:not([kind="primary"]):hover {
    border-color:#38bdf8 !important;
    color:#fff !important;
    background:#11223a !important;
}

/* Text */
.stMarkdown p, .stMarkdown li { color:#dbe5f2 !important; line-height:1.72; }
.stMarkdown h1, .stMarkdown h2, .stMarkdown h3, .stMarkdown h4 {
    color:#f8fafc !important;
}
.section-title {
    color:#f8fafc;
    font-size:1.35rem;
    font-weight:800;
    margin:.2rem 0 .9rem;
}
.muted { color:#8293aa; font-size:.88rem; }

/* Pipeline */
.pipeline-card {
    background:#0d192b;
    border:1px solid #223149;
    border-radius:15px;
    padding:1rem 1.05rem;
    margin-bottom:.65rem;
}
.pipeline-top {
    display:flex;
    align-items:center;
    justify-content:space-between;
    gap:.75rem;
}
.pipeline-name {
    color:#f1f5f9;
    font-weight:750;
    font-size:.96rem;
}
.pipeline-number { color:#38bdf8; margin-right:.35rem; }
.status-done, .status-running, .status-waiting {
    font-size:.72rem;
    font-weight:800;
    padding:.25rem .5rem;
    border-radius:999px;
    white-space:nowrap;
}
.status-done {
    color:#86efac;
    background:rgba(34,197,94,.12);
    border:1px solid rgba(34,197,94,.2);
}
.status-running {
    color:#7dd3fc;
    background:rgba(14,165,233,.12);
    border:1px solid rgba(14,165,233,.2);
}
.status-waiting {
    color:#94a3b8;
    background:rgba(148,163,184,.08);
    border:1px solid rgba(148,163,184,.15);
}
.pipeline-description {
    color:#8293aa;
    font-size:.82rem;
    margin-top:.55rem;
}

/* Metrics */
div[data-testid="stMetric"] {
    background:#0d192b !important;
    border:1px solid #223149 !important;
    border-radius:14px !important;
    padding:.8rem 1rem !important;
}
div[data-testid="stMetric"] label { color:#91a2b8 !important; }
div[data-testid="stMetric"] [data-testid="stMetricValue"] {
    color:#f8fafc !important;
    font-size:1.2rem !important;
}

/* Report */
.report-shell {
    background:#0b1728;
    border:1px solid #24344c;
    border-radius:18px;
    padding:1.4rem 1.5rem;
    color:#d5dfec;
    overflow-wrap:anywhere;
}
.report-shell h1, .report-shell h2, .report-shell h3,
.report-shell h4 { color:#f8fafc !important; }
.report-shell p, .report-shell li {
    color:#d5dfec !important;
    line-height:1.78 !important;
}
.report-shell table {
    width:100%;
    border-collapse:collapse;
    margin:1rem 0;
}
.report-shell th {
    background:#122139;
    color:#f8fafc;
    padding:.65rem;
    border:1px solid #2a3b55;
    text-align:left;
}
.report-shell td {
    color:#d5dfec;
    padding:.65rem;
    border:1px solid #263851;
}

/* Markdown rendered inside the Streamlit report container */
.report-markdown {
    color:#d5dfec;
}
.report-markdown h1,
.report-markdown h2,
.report-markdown h3,
.report-markdown h4 {
    color:#f8fafc !important;
    margin-top:1.2rem;
}
.report-markdown p,
.report-markdown li {
    color:#d5dfec !important;
    line-height:1.78 !important;
}
.report-markdown a {
    color:#67e8f9 !important;
}
.report-markdown code {
    color:#bae6fd;
    background:#111f35;
    padding:.12rem .3rem;
    border-radius:4px;
}

/* Critic */
.critic-shell {
    background:linear-gradient(135deg,rgba(124,58,237,.10),rgba(14,165,233,.06));
    border:1px solid rgba(124,58,237,.25);
    border-radius:18px;
    padding:1.25rem 1.4rem;
}

/* Raw details */
.readable-text {
    background:#0b1728;
    border:1px solid #223149;
    border-radius:12px;
    padding:1rem 1.1rem;
    color:#d5dfec;
    line-height:1.7;
    white-space:pre-wrap;
    overflow-wrap:anywhere;
    max-height:520px;
    overflow-y:auto;
}

div[data-testid="stExpander"] {
    background:#0b1728 !important;
    border:1px solid #223149 !important;
    border-radius:14px !important;
}

hr { border-color:#1c2b40 !important; }
.footer {
    text-align:center;
    color:#66788f;
    font-size:.75rem;
}

@media (max-width:800px) {
    .hero-title { font-size:3rem; }
    .block-container { padding-left:1rem; padding-right:1rem; }
}
</style>
''',
    unsafe_allow_html=True,
)

# ============================================================
# STATE
# ============================================================

if "results" not in st.session_state:
    st.session_state.results = {}
if "running" not in st.session_state:
    st.session_state.running = False
if "done" not in st.session_state:
    st.session_state.done = False

# ============================================================
# HERO
# ============================================================

st.markdown(
    '''
    <div class="hero">
        <div class="eyebrow">MULTI-AGENT AI SYSTEM</div>
        <div class="hero-title">Research<span>Agent</span></div>
        <div class="hero-subtitle">
            A collaborative AI research system that searches the web,
            reads trusted sources, writes a structured report,
            and critiques the final result.
        </div>
    </div>
    ''',
    unsafe_allow_html=True,
)

st.divider()

# ============================================================
# INPUT + PIPELINE
# ============================================================

left, right = st.columns([1.15, 1], gap="large")

with left:
    with st.container(border=True):
        st.markdown("### 🔎 Research")

        topic = st.text_input(
            "Research Topic",
            placeholder="e.g. Latest AI agent developments in 2026",
            key="topic_input",
        )

        st.caption("Tip: Be specific about topic, date, industry, or audience.")

        run_btn = st.button(
            "⚡ Run Research Pipeline",
            use_container_width=True,
            type="primary",
        )

    st.markdown("### Try an example")

    examples = [
        "Impact of AI on the job market in 2026",
        "Latest AI agents in 2026",
        "Future of LLMs in the technology industry",
        "Remote agentic AI jobs for freshers",
    ]

    def set_topic(example):
        st.session_state.topic_input = example

    for index, example in enumerate(examples):
        st.button(
            example,
            key=f"example_{index}",
            use_container_width=True,
            on_click=set_topic,
            args=(example,),
        )

with right:
    st.markdown(
        '<div class="section-title">Research Pipeline</div>',
        unsafe_allow_html=True,
    )

    results = st.session_state.results

    steps = [
        ("01", "Search Agent", "Finds recent and reliable sources", "search"),
        ("02", "Reader Agent", "Scrapes the most relevant source", "reader"),
        ("03", "Writer Chain", "Creates the structured research report", "writer"),
        ("04", "Critic Chain", "Reviews and scores the report", "critic"),
    ]

    for number, name, description, key in steps:
        if key in results:
            icon, status, css = "✓", "DONE", "status-done"
        elif st.session_state.running:
            icon, status, css = "●", "RUNNING", "status-running"
        else:
            icon, status, css = "○", "WAITING", "status-waiting"

        st.markdown(
            f'''
            <div class="pipeline-card">
                <div class="pipeline-top">
                    <div class="pipeline-name">
                        <span class="pipeline-number">{number}</span>{name}
                    </div>
                    <div class="{css}">{icon} {status}</div>
                </div>
                <div class="pipeline-description">{description}</div>
            </div>
            ''',
            unsafe_allow_html=True,
        )

# ============================================================
# START
# ============================================================

if run_btn:
    if not topic.strip():
        st.warning("Please enter a research topic first.")
    else:
        st.session_state.results = {}
        st.session_state.running = True
        st.session_state.done = False
        st.rerun()

# ============================================================
# EXECUTION
# ============================================================

if st.session_state.running and not st.session_state.done:
    topic_value = st.session_state.topic_input
    results = {}

    progress = st.progress(0, text="Starting research pipeline...")

    with st.status("🔍 Search Agent — searching the web...", expanded=True) as status:
        search_agent = build_search_agent()
        search_response = search_agent.invoke({
            "messages": [
                ("user", f"Find recent, reliable and detailed information about: {topic_value}")
            ]
        })
        results["search"] = search_response["messages"][-1].content
        st.session_state.results = dict(results)
        status.update(label="✓ Search Agent completed", state="complete", expanded=False)

    progress.progress(25, text="Search completed • Reader Agent is next...")

    with st.status("📄 Reader Agent — reading a relevant source...", expanded=True) as status:
        reader_agent = build_reader_agent()
        reader_response = reader_agent.invoke({
            "messages": [
                (
                    "user",
                    (
                        f"Based on the following search results about '{topic_value}', "
                        "pick the most relevant URL and scrape it for deeper content.\n\n"
                        "Search Results:\n"
                        f"{results['search'][:1500]}"
                    ),
                )
            ]
        })
        results["reader"] = reader_response["messages"][-1].content
        st.session_state.results = dict(results)
        status.update(label="✓ Reader Agent completed", state="complete", expanded=False)

    progress.progress(50, text="Sources read • Writer Chain is drafting...")

    with st.status("✍️ Writer Chain — creating the report...", expanded=True) as status:
        research_combined = (
            "SEARCH RESULTS:\n"
            f"{results['search']}\n\n"
            "DETAILED SCRAPED CONTENT:\n"
            f"{results['reader']}"
        )
        results["writer"] = writer_chain.invoke({
            "topic": topic_value,
            "research": research_combined,
        })
        st.session_state.results = dict(results)
        status.update(label="✓ Writer Chain completed", state="complete", expanded=False)

    progress.progress(75, text="Draft completed • Critic Chain is reviewing...")

    with st.status("🧐 Critic Chain — reviewing the report...", expanded=True) as status:
        results["critic"] = critic_chain.invoke({"report": results["writer"]})
        st.session_state.results = dict(results)
        status.update(label="✓ Critic Chain completed", state="complete", expanded=False)

    progress.progress(100, text="Research pipeline completed ✓")

    st.session_state.running = False
    st.session_state.done = True
    time.sleep(0.25)
    st.rerun()

# ============================================================
# RESULTS
# ============================================================

results = st.session_state.results

if results:
    st.divider()
    st.markdown(
        '<div class="section-title">Research Results</div>',
        unsafe_allow_html=True,
    )

    m1, m2, m3, m4 = st.columns(4)

    with m1:
        st.metric("Search Agent", "Complete" if "search" in results else "Pending")
    with m2:
        st.metric("Reader Agent", "Complete" if "reader" in results else "Pending")
    with m3:
        st.metric("Writer Chain", "Complete" if "writer" in results else "Pending")
    with m4:
        st.metric("Critic Chain", "Complete" if "critic" in results else "Pending")

    st.write("")

    if "writer" in results:
        with st.container(border=True):
            st.markdown("## 📝 Final Research Report")
            st.markdown(
                '<div class="muted">Generated from the collected web research and extracted source content.</div>',
                unsafe_allow_html=True,
            )
            st.write("")

            # IMPORTANT: render the report as Markdown, not st.code().
            # This keeps headings, bullets and tables readable.
            st.markdown(
                '<div class="report-shell">',
                unsafe_allow_html=True,
            )
            st.markdown(results["writer"])
            st.markdown(
                '</div>',
                unsafe_allow_html=True,
            )

            st.write("")
            st.download_button(
                "⬇️ Download Research Report",
                data=results["writer"],
                file_name=f"research_report_{int(time.time())}.md",
                mime="text/markdown",
            )

    if "critic" in results:
        with st.container(border=True):
            st.markdown("## 🧐 Critic Feedback")
            st.markdown(results["critic"])

    st.markdown("### 🔎 Research Details")

    tab_search, tab_reader = st.tabs(
        ["🌐 Search Sources", "📄 Scraped Content"]
    )

    with tab_search:
        if "search" in results:
            st.markdown("#### Sources discovered by Search Agent")
            st.markdown(
                f'<div class="readable-text">{html.escape(str(results["search"]))}</div>',
                unsafe_allow_html=True,
            )

    with tab_reader:
        if "reader" in results:
            st.markdown("#### Content extracted by Reader Agent")
            st.markdown(
                f'<div class="readable-text">{html.escape(str(results["reader"]))}</div>',
                unsafe_allow_html=True,
            )

st.divider()
st.markdown(
    '<div class="footer">ResearchAgent · LangChain · Google Gemini · Tavily · Streamlit</div>',
    unsafe_allow_html=True,
)