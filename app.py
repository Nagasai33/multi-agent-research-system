import time

import streamlit as st

from src.agents.agents import (
    build_search_agent,
    build_reader_agent,
    writer_chain,
    critic_chain,
)


# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="ResearchAgent",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="collapsed",
)


# ============================================================
# CUSTOM CSS
#
# IMPORTANT:
# We use Streamlit's native UI components for the actual page
# layout. Do NOT put custom <div> HTML around the UI.
# That was the reason your previous version displayed HTML
# source code instead of rendering the header/cards.
# ============================================================

st.markdown(
    """
    <style>

    /* ---------- App background ---------- */

    .stApp {
        background:
            radial-gradient(
                circle at 10% 10%,
                rgba(56, 189, 248, 0.12),
                transparent 28%
            ),
            radial-gradient(
                circle at 90% 90%,
                rgba(139, 92, 246, 0.12),
                transparent 30%
            ),
            linear-gradient(
                180deg,
                #07111f 0%,
                #0a1729 100%
            );
    }

    .block-container {
        max-width: 1250px;
        padding-top: 2rem;
        padding-bottom: 4rem;
    }

    #MainMenu,
    footer,
    header {
        visibility: hidden;
    }


    /* ---------- Hero ---------- */

    .hero-eyebrow {
        color: #38bdf8 !important;
        font-size: 0.75rem !important;
        font-weight: 800 !important;
        letter-spacing: 0.20em !important;
        text-transform: uppercase !important;
        text-align: center !important;
        margin-bottom: 0.6rem !important;
    }

    .hero-title {
        text-align: center !important;
        font-size: clamp(2.5rem, 6vw, 4.5rem) !important;
        font-weight: 800 !important;
        line-height: 1 !important;
        letter-spacing: -0.04em !important;
        color: #f8fafc !important;
        margin-bottom: 0.8rem !important;
    }

    .hero-title-accent {
        color: #38bdf8 !important;
    }

    .hero-subtitle {
        max-width: 700px;
        margin: 0 auto !important;
        text-align: center !important;
        color: #a8b7ca !important;
        font-size: 1rem !important;
        line-height: 1.7 !important;
    }


    /* ---------- Text input ---------- */

    div[data-testid="stTextInput"] label {
        color: #38bdf8 !important;
        font-size: 0.75rem !important;
        font-weight: 800 !important;
        letter-spacing: 0.12em !important;
        text-transform: uppercase !important;
    }

    div[data-testid="stTextInput"] input {
        background-color: #111c2e !important;
        color: #f8fafc !important;
        -webkit-text-fill-color: #f8fafc !important;
        border: 1px solid #334155 !important;
        border-radius: 12px !important;
        padding: 0.85rem 1rem !important;
        font-size: 1rem !important;
        caret-color: #38bdf8 !important;
    }

    div[data-testid="stTextInput"] input:focus {
        background-color: #111c2e !important;
        color: #ffffff !important;
        -webkit-text-fill-color: #ffffff !important;
        border-color: #38bdf8 !important;
        box-shadow: 0 0 0 3px rgba(56, 189, 248, 0.14) !important;
    }

    div[data-testid="stTextInput"] input::placeholder {
        color: #64748b !important;
        opacity: 1 !important;
    }


    /* ---------- Buttons ---------- */

    div.stButton > button {
        width: 100%;
        min-height: 46px;
        border: none !important;
        border-radius: 12px !important;
        background: linear-gradient(
            135deg,
            #0ea5e9,
            #7c3aed
        ) !important;
        color: #ffffff !important;
        font-weight: 700 !important;
        transition: transform 0.2s ease, box-shadow 0.2s ease !important;
    }

    div.stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 10px 28px rgba(56, 189, 248, 0.25) !important;
    }


    /* ---------- Native bordered containers ---------- */

    div[data-testid="stVerticalBlockBorderWrapper"] {
        background: rgba(15, 23, 42, 0.68);
        border-color: rgba(56, 189, 248, 0.18) !important;
        border-radius: 18px !important;
    }


    /* ---------- General text ---------- */

    .stMarkdown p,
    .stMarkdown li {
        color: #dbe5f2;
        line-height: 1.7;
    }

    .stMarkdown h1,
    .stMarkdown h2,
    .stMarkdown h3,
    .stMarkdown h4 {
        color: #f8fafc;
    }

    .section-heading {
        color: #f8fafc !important;
        font-size: 1.35rem !important;
        font-weight: 800 !important;
    }


    /* ---------- Metrics ---------- */

    div[data-testid="stMetric"] {
        background: rgba(15, 23, 42, 0.68);
        border: 1px solid #1e293b;
        border-radius: 14px;
        padding: 0.8rem;
    }


    /* ---------- Download button ---------- */

    div[data-testid="stDownloadButton"] button {
        border-radius: 10px !important;
    }

    </style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# SESSION STATE
# ============================================================

if "results" not in st.session_state:
    st.session_state.results = {}

if "running" not in st.session_state:
    st.session_state.running = False

if "done" not in st.session_state:
    st.session_state.done = False


# ============================================================
# HERO
#
# No custom HTML here.
# This is intentionally native Streamlit Markdown.
# ============================================================

st.markdown(
    '<div class="hero-eyebrow">MULTI-AGENT AI SYSTEM</div>',
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="hero-title">Research<span class="hero-title-accent">Agent</span></div>',
    unsafe_allow_html=True,
)

st.markdown(
    """
    <p class="hero-subtitle">
        A collaborative AI research system that searches the web,
        reads trusted sources, writes a structured report,
        and critiques the final result.
    </p>
    """,
    unsafe_allow_html=True,
)

st.divider()


# ============================================================
# MAIN INPUT + PIPELINE
# ============================================================

left, right = st.columns([1.35, 1], gap="large")


# ============================================================
# LEFT — SEARCH
# ============================================================

with left:

    with st.container(border=True):

        st.markdown("### 🔎 Research")

        topic = st.text_input(
            "Research Topic",
            placeholder="Type your research topic here...",
            key="topic_input",
        )

        st.caption(
            "Example: Impact of AI on the job market in 2026"
        )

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
        "Roadmap for AGI development",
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


# ============================================================
# RIGHT — PIPELINE
# ============================================================

with right:

    st.markdown(
        '<p class="section-heading">Research Pipeline</p>',
        unsafe_allow_html=True,
    )

    results = st.session_state.results

    steps = [
        (
            "01",
            "Search Agent",
            "Finds recent and reliable sources",
            "search",
        ),
        (
            "02",
            "Reader Agent",
            "Scrapes the most relevant source",
            "reader",
        ),
        (
            "03",
            "Writer Chain",
            "Creates the research report",
            "writer",
        ),
        (
            "04",
            "Critic Chain",
            "Reviews and scores the report",
            "critic",
        ),
    ]

    for number, name, description, key in steps:

        if key in results:
            icon = "✅"
            status = "DONE"

        elif st.session_state.running:
            icon = "🔵"
            status = "RUNNING"

        else:
            icon = "⚪"
            status = "WAITING"

        with st.container(border=True):

            row1, row2 = st.columns([5, 1])

            with row1:
                st.markdown(
                    f"**{number}  {name}**"
                )

            with row2:
                st.markdown(
                    f"{icon} **{status}**"
                )

            st.caption(description)


# ============================================================
# START PIPELINE
# ============================================================

if run_btn:

    if not topic.strip():

        st.warning(
            "Please enter a research topic first."
        )

    else:

        st.session_state.results = {}
        st.session_state.running = True
        st.session_state.done = False

        st.rerun()


# ============================================================
# EXECUTE PIPELINE
# ============================================================

if (
    st.session_state.running
    and not st.session_state.done
):

    topic_value = st.session_state.topic_input

    results = {}


    # --------------------------------------------------------
    # STEP 1 — SEARCH
    # --------------------------------------------------------

    with st.status(
        "🔍 Search Agent is working...",
        expanded=True,
    ) as status:

        search_agent = build_search_agent()

        search_response = search_agent.invoke(
            {
                "messages": [
                    (
                        "user",
                        (
                            "Find recent, reliable and detailed "
                            f"information about: {topic_value}"
                        ),
                    )
                ]
            }
        )

        results["search"] = (
            search_response["messages"][-1].content
        )

        st.session_state.results = dict(results)

        status.update(
            label="✓ Search Agent completed",
            state="complete",
            expanded=False,
        )


    # --------------------------------------------------------
    # STEP 2 — READER
    # --------------------------------------------------------

    with st.status(
        "📄 Reader Agent is working...",
        expanded=True,
    ) as status:

        reader_agent = build_reader_agent()

        reader_response = reader_agent.invoke(
            {
                "messages": [
                    (
                        "user",
                        (
                            f"Based on the following search results "
                            f"about '{topic_value}', pick the most "
                            "relevant URL and scrape it for deeper "
                            "content.\n\n"
                            "Search Results:\n"
                            f"{results['search'][:1500]}"
                        ),
                    )
                ]
            }
        )

        results["reader"] = (
            reader_response["messages"][-1].content
        )

        st.session_state.results = dict(results)

        status.update(
            label="✓ Reader Agent completed",
            state="complete",
            expanded=False,
        )


    # --------------------------------------------------------
    # STEP 3 — WRITER
    # --------------------------------------------------------

    with st.status(
        "✍️ Writer is creating the report...",
        expanded=True,
    ) as status:

        research_combined = (
            "SEARCH RESULTS:\n"
            f"{results['search']}\n\n"
            "DETAILED SCRAPED CONTENT:\n"
            f"{results['reader']}"
        )

        results["writer"] = writer_chain.invoke(
            {
                "topic": topic_value,
                "research": research_combined,
            }
        )

        st.session_state.results = dict(results)

        status.update(
            label="✓ Writer completed",
            state="complete",
            expanded=False,
        )


    # --------------------------------------------------------
    # STEP 4 — CRITIC
    # --------------------------------------------------------

    with st.status(
        "🧐 Critic is reviewing the report...",
        expanded=True,
    ) as status:

        results["critic"] = critic_chain.invoke(
            {
                "report": results["writer"]
            }
        )

        st.session_state.results = dict(results)

        status.update(
            label="✓ Critic completed",
            state="complete",
            expanded=False,
        )


    st.session_state.running = False
    st.session_state.done = True

    st.rerun()


# ============================================================
# RESULTS
# ============================================================

results = st.session_state.results

if results:

    st.divider()

    st.markdown(
        '<p class="section-heading">Research Results</p>',
        unsafe_allow_html=True,
    )


    # ========================================================
    # SUMMARY METRICS
    # ========================================================

    m1, m2, m3, m4 = st.columns(4)

    with m1:
        st.metric(
            "Search",
            "Complete" if "search" in results else "Pending",
        )

    with m2:
        st.metric(
            "Reader",
            "Complete" if "reader" in results else "Pending",
        )

    with m3:
        st.metric(
            "Writer",
            "Complete" if "writer" in results else "Pending",
        )

    with m4:
        st.metric(
            "Critic",
            "Complete" if "critic" in results else "Pending",
        )


    # ========================================================
    # FINAL REPORT
    # ========================================================

    if "writer" in results:

        with st.container(border=True):

            st.markdown("## 📝 Final Research Report")

            st.markdown(results["writer"])

            st.download_button(
                "⬇️ Download Research Report",
                data=results["writer"],
                file_name=(
                    f"research_report_{int(time.time())}.md"
                ),
                mime="text/markdown",
            )


    # ========================================================
    # CRITIC
    # ========================================================

    if "critic" in results:

        with st.container(border=True):

            st.markdown("## 🧐 Critic Feedback")

            st.markdown(results["critic"])


    # ========================================================
    # DETAILS
    # ========================================================

    tab_search, tab_reader = st.tabs(
        [
            "🔍 Search Sources",
            "📄 Scraped Content",
        ]
    )

    with tab_search:

        if "search" in results:

            st.markdown(
                "### Sources discovered by Search Agent"
            )

            st.code(
                results["search"],
                language="text",
            )


    with tab_reader:

        if "reader" in results:

            st.markdown(
                "### Content extracted by Reader Agent"
            )

            st.code(
                results["reader"],
                language="text",
            )


# ============================================================
# FOOTER
# ============================================================

st.divider()

st.caption(
    "ResearchAgent · LangChain · Google Gemini · Tavily · Streamlit"
)