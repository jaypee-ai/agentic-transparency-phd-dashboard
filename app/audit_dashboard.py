"""Interactive Streamlit Ph.D. Audit Dashboard with Institutional Sidebar Branding."""

import base64
import gzip
import json
from pathlib import Path
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="AGENTIC TRANSPARENCY: A MULTI-AGENT LLM FRAMEWORK FOR REGULATORY COMPLIANT CREDIT RISK EXPLAINABILITY - DASHBOARD",
    page_icon="🛡️",
    layout="wide",
)

EXP_DIR = Path(__file__).resolve().parents[1]
OUT_DIR = EXP_DIR / "outputs"
RESULTS_TOP5_DIR = EXP_DIR / "results_top5"
COMP_DIR = RESULTS_TOP5_DIR / "comparison"
SEM4_V1_DIR = EXP_DIR / "results_sem4"
SEM4_V2_DIR = EXP_DIR / "results_sem4_v2"
LOGO_PATH = Path(__file__).resolve().parent / "assets" / "dbu_logo.png"

# Global polished styling (works cleanly in both Light & Dark themes)
st.markdown(
    """
    <style>
      .block-container { padding-top: 1.3rem; padding-bottom: 2rem; }
      .hero-banner {
        background: linear-gradient(135deg, #0f294a 0%, #1b4372 60%, #1e5b70 100%);
        color: #ffffff;
        padding: 1.35rem 1.65rem;
        border-radius: 12px;
        box-shadow: 0 6px 18px rgba(15, 41, 74, 0.18);
        margin-bottom: 1.0rem;
      }
      .hero-title {
        font-size: 1.35rem;
        font-weight: 800;
        letter-spacing: 0.02em;
        line-height: 1.3;
        margin: 0;
        color: #ffffff;
      }
      /* Bold, colored, visually appealing navigation tabs */
      div[data-baseweb="tab-list"] {
        gap: 0.55rem;
        background: #f1f5f9;
        padding: 0.45rem;
        border-radius: 12px;
        border: 1px solid #cbd5e1;
        flex-wrap: wrap;
      }
      div[data-baseweb="tab-highlight"] {
        display: none !important;
      }
      button[data-baseweb="tab"] {
        border-radius: 9px !important;
        padding: 0.55rem 0.95rem !important;
        border: 2px solid transparent !important;
        background: #ffffff !important;
        transition: all 0.18s ease !important;
        box-shadow: 0 1px 3px rgba(15, 23, 42, 0.06);
      }
      button[data-baseweb="tab"] p,
      button[data-baseweb="tab"] span,
      button[data-baseweb="tab"] div {
        font-weight: 800 !important;
        font-size: 0.88rem !important;
        letter-spacing: 0.01em;
      }
      button[data-baseweb="tab"]:nth-child(1) { border-color: #c7d2fe !important; color: #3730a3 !important; }
      button[data-baseweb="tab"]:nth-child(1) p { color: #3730a3 !important; }
      button[data-baseweb="tab"]:nth-child(2) { border-color: #99f6e4 !important; color: #0f766e !important; }
      button[data-baseweb="tab"]:nth-child(2) p { color: #0f766e !important; }
      button[data-baseweb="tab"]:nth-child(3) { border-color: #ddd6fe !important; color: #6d28d9 !important; }
      button[data-baseweb="tab"]:nth-child(3) p { color: #6d28d9 !important; }
      button[data-baseweb="tab"]:nth-child(4) { border-color: #a7f3d0 !important; color: #047857 !important; }
      button[data-baseweb="tab"]:nth-child(4) p { color: #047857 !important; }
      button[data-baseweb="tab"]:nth-child(5) { border-color: #fde68a !important; color: #b45309 !important; }
      button[data-baseweb="tab"]:nth-child(5) p { color: #b45309 !important; }
      button[data-baseweb="tab"]:nth-child(6) { border-color: #bae6fd !important; color: #0369a1 !important; }
      button[data-baseweb="tab"]:nth-child(6) p { color: #0369a1 !important; }

      button[data-baseweb="tab"]:hover {
        transform: translateY(-1px);
        box-shadow: 0 4px 10px rgba(15, 23, 42, 0.10);
      }
      button[data-baseweb="tab"][aria-selected="true"]:nth-child(1) {
        background: linear-gradient(135deg, #312e81, #4338ca) !important;
        border-color: #312e81 !important;
      }
      button[data-baseweb="tab"][aria-selected="true"]:nth-child(2) {
        background: linear-gradient(135deg, #115e59, #0f766e) !important;
        border-color: #115e59 !important;
      }
      button[data-baseweb="tab"][aria-selected="true"]:nth-child(3) {
        background: linear-gradient(135deg, #5b21b6, #7c3aed) !important;
        border-color: #5b21b6 !important;
      }
      button[data-baseweb="tab"][aria-selected="true"]:nth-child(4) {
        background: linear-gradient(135deg, #065f46, #059669) !important;
        border-color: #065f46 !important;
      }
      button[data-baseweb="tab"][aria-selected="true"]:nth-child(5) {
        background: linear-gradient(135deg, #b45309, #d97706) !important;
        border-color: #b45309 !important;
      }
      button[data-baseweb="tab"][aria-selected="true"]:nth-child(6) {
        background: linear-gradient(135deg, #075985, #0284c7) !important;
        border-color: #075985 !important;
      }
      button[data-baseweb="tab"][aria-selected="true"] p,
      button[data-baseweb="tab"][aria-selected="true"] span,
      button[data-baseweb="tab"][aria-selected="true"] div {
        color: #ffffff !important;
      }
      .rq-card {
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-left: 6px solid #3730a3;
        border-radius: 10px;
        padding: 1.05rem 1.25rem;
        margin-bottom: 0.9rem;
        color: #0f172a;
        box-shadow: 0 3px 10px rgba(15, 23, 42, 0.05);
      }
      .rq-badge {
        display: inline-block;
        padding: 0.2rem 0.65rem;
        border-radius: 999px;
        font-size: 0.74rem;
        font-weight: 800;
        letter-spacing: 0.04em;
        text-transform: uppercase;
        margin-bottom: 0.45rem;
      }
      .rq-question {
        font-size: 0.98rem;
        font-weight: 700;
        color: #0f294a;
        line-height: 1.45;
        margin-bottom: 0.5rem;
      }
      .rq-hyp {
        font-size: 0.85rem;
        color: #334155;
        background: #f8fafc;
        border-radius: 8px;
        padding: 0.6rem 0.8rem;
        border: 1px solid #e2e8f0;
      }
      .kpi-card {
        background: rgba(248, 250, 252, 0.92);
        border: 1px solid #e2e8f0;
        border-top: 4px solid #1b4372;
        border-radius: 10px;
        padding: 0.85rem 1rem;
        color: #0f172a;
        box-shadow: 0 2px 8px rgba(15, 23, 42, 0.05);
      }
      .kpi-label { font-size: 0.72rem; font-weight: 700; text-transform: uppercase; color: #475569; letter-spacing: 0.04em; }
      .kpi-value { font-size: 1.35rem; font-weight: 800; color: #0f294a; margin: 0.15rem 0; }
      .kpi-foot { font-size: 0.78rem; color: #334155; }
      .sidebar-card {
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 10px;
        padding: 0.85rem 0.95rem;
        margin-bottom: 0.65rem;
        color: #0f172a;
        box-shadow: 0 2px 6px rgba(15, 23, 42, 0.05);
      }
      .sb-label { font-size: 0.68rem; font-weight: 700; text-transform: uppercase; color: #64748b; letter-spacing: 0.05em; margin-top: 0.45rem; }
      .sb-label:first-child { margin-top: 0; }
      .sb-val { font-size: 0.90rem; font-weight: 700; color: #0f172a; line-height: 1.25; }
      .sb-sub { font-size: 0.78rem; color: #334155; }
      .sb-roll { font-size: 0.80rem; font-weight: 700; color: #059669; font-family: monospace; }
    </style>
    """,
    unsafe_allow_html=True,
)


def _open_jsonl(folder: Path, stem: str):
    gz_p = folder / f"{stem}.jsonl.gz"
    raw_p = folder / f"{stem}.jsonl"
    if gz_p.exists():
        with gzip.open(gz_p, "rt", encoding="utf-8") as f:
            for line in f:
                yield json.loads(line)
    else:
        with open(raw_p, "r", encoding="utf-8") as f:
            for line in f:
                yield json.loads(line)


@st.cache_data(max_entries=1)
def load_model_bundle(folder: Path):
    bench_df = pd.read_csv(folder / "underwriter_benchmark.csv")
    summary_df = pd.read_csv(folder / "audit_summary_by_arm.csv")
    det_gz = folder / "audit_detailed_results.csv.gz"
    det_raw = folder / "audit_detailed_results.csv"
    audit_df = pd.read_csv(det_gz if det_gz.exists() else det_raw)
    with open(folder / "hypothesis_test_results.json", "r", encoding="utf-8") as f:
        hyp_json = json.load(f)
    locks = {rec["application_id"]: rec for rec in _open_jsonl(folder, "pramana_epistemic_locks")}
    notices = {
        (rec["application_id"], rec["arm"], rec["language"]): rec
        for rec in _open_jsonl(folder, "generated_notices")
    }
    return bench_df, summary_df, audit_df, hyp_json, locks, notices


def _has_results(folder: Path) -> bool:
    return (folder / "audit_detailed_results.csv").exists() or (folder / "audit_detailed_results.csv.gz").exists()


available_models = {}
for label, sub in [
    ("Llama-3.1-8B (SHAP = 5)", "llama31"),
    ("Qwen2.5-7B (SHAP = 5)", "qwen25"),
    ("Mistral-7B (SHAP = 5)", "mistral"),
]:
    cand = RESULTS_TOP5_DIR / sub
    if _has_results(cand):
        available_models[label] = cand
if not available_models and _has_results(OUT_DIR):
    available_models["Default (outputs/)"] = OUT_DIR

if not available_models:
    st.warning("No experiment outputs found yet in `outputs/` or `results_top5/`.")
    st.stop()

# ==================== LEFT SIDEBAR (Logo + Scholar + Supervisor + Institution) ====================
with st.sidebar:
    if LOGO_PATH.exists():
        b64_logo = base64.b64encode(LOGO_PATH.read_bytes()).decode("ascii")
        st.markdown(
            f"<div class='sidebar-card' style='text-align:center; padding:0.65rem 0.7rem;'>"
            f"<img src='data:image/png;base64,{b64_logo}' style='width:100%; height:auto; display:block;' />"
            f"</div>",
            unsafe_allow_html=True,
        )

    st.markdown(
        "<div class='sidebar-card'>"
        "<div class='sb-label'>Ph.D. Research Scholar</div>"
        "<div class='sb-val'>Prajapati Jaiprakash Ramashrey</div>"
        "<div class='sb-roll'>Roll No. 25380178004</div>"
        "<div class='sb-label'>Research Supervisor</div>"
        "<div class='sb-val'>Prof. (Dr.) Himangi Verma</div>"
        "<div class='sb-sub'>Faculty of Computer Engineering &amp; Science</div>"
        "<div class='sb-label'>Institution</div>"
        "<div class='sb-val'>Desh Bhagat University</div>"
        "<div class='sb-sub'>Mandi Gobindgarh, Punjab, India</div>"
        "</div>",
        unsafe_allow_html=True,
    )

    st.markdown("### Agentic LLM Selection")
    selected_model_label = st.selectbox("Active Agentic LLM Bundle", list(available_models.keys()))

    st.markdown(
        "<div style='margin-top:1.75rem; padding-top:0.65rem; border-top:1px solid #cbd5e1; "
        "font-size:0.72rem; font-weight:400; line-height:1.45; color:#64748b;'>"
        "Prajapati Jaiprakash Ramashrey<br>"
        "Associate Vice President - Artificial Intelligence and Cognitive Science<br>"
        "BARCINDIA"
        "</div>",
        unsafe_allow_html=True,
    )

active_dir = available_models[selected_model_label]
bench_df, summary_df, audit_df, hyp_json, locks, notices = load_model_bundle(active_dir)

# ==================== MAIN HERO BANNER & KPI CARDS ====================
st.markdown(
    "<div class='hero-banner'>"
    "<div class='hero-title'>AGENTIC TRANSPARENCY: A MULTI-AGENT LLM FRAMEWORK FOR REGULATORY COMPLIANT CREDIT RISK EXPLAINABILITY - DASHBOARD</div>"
    "</div>",
    unsafe_allow_html=True,
)

top_uw = bench_df[bench_df["is_tree_shap_exact"] == True].iloc[0]
row_raw = summary_df[summary_df["arm"] == "arm_a_raw_llm"].iloc[0]
row_en = summary_df[(summary_df["arm"] == "arm_c_dual_agent") & (summary_df["language"] == "en")].iloc[0]
row_hi = summary_df[(summary_df["arm"] == "arm_c_dual_agent") & (summary_df["language"] == "hi")].iloc[0]

k1, k2, k3, k4 = st.columns(4)
with k1:
    st.markdown(
        f"<div class='kpi-card'>"
        f"<div class='kpi-label'>Underwriter ({top_uw['model']})</div>"
        f"<div class='kpi-value'>AUC {top_uw['roc_auc']:.4f}</div>"
        f"<div class='kpi-foot'>Gini <b>{top_uw.get('gini', 0):.3f}</b> &bull; KS <b>{top_uw.get('ks_stat', 0):.3f}</b> &bull; Lift <b>{top_uw.get('lift_top10_pct', 0):.2f}x</b></div>"
        f"</div>",
        unsafe_allow_html=True,
    )
with k2:
    st.markdown(
        f"<div class='kpi-card' style='border-top-color:#059669;'>"
        f"<div class='kpi-label'>Rank Concordance (Nyaya)</div>"
        f"<div class='kpi-value'>&tau; = {row_en['kendall_tau']:.4f}</div>"
        f"<div class='kpi-foot'>EN: <b>{row_en['kendall_tau']:.3f}</b> &bull; HI: <b>{row_hi['kendall_tau']:.3f}</b> (vs Raw: {row_raw['kendall_tau']:.3f})</div>"
        f"</div>",
        unsafe_allow_html=True,
    )
with k3:
    her_drop = (row_raw["her_rate"] - row_en["her_rate"]) * 100
    st.markdown(
        f"<div class='kpi-card' style='border-top-color:#dc2626;'>"
        f"<div class='kpi-label'>Hallucination Drop (Pramana)</div>"
        f"<div class='kpi-value'>-{her_drop:.1f}% HER</div>"
        f"<div class='kpi-foot'>Raw LLM: <b>{row_raw['her_rate']:.3f}</b> &rarr; Dual-Agent EN: <b>{row_en['her_rate']:.3f}</b></div>"
        f"</div>",
        unsafe_allow_html=True,
    )
with k4:
    st.markdown(
        f"<div class='kpi-card' style='border-top-color:#d97706;'>"
        f"<div class='kpi-label'>RBI Compliance (Dharma)</div>"
        f"<div class='kpi-value'>{row_en['rbi_score']:.3f} EN / {row_hi['rbi_score']:.3f} HI</div>"
        f"<div class='kpi-foot'>STS: <b>{row_en['sts']:.3f}</b> (EN) &bull; <b>{row_hi['sts']:.3f}</b> (HI) &bull; n={int(row_en['n_notices']):,}</div>"
        f"</div>",
        unsafe_allow_html=True,
    )

st.write("")

# ==================== 6 COLORED BOLD TABS ====================
tab_rq, tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "Research Questions & Findings",
    "Underwriter Benchmark (BFSI)",
    "Cross-LLM & K=3 vs K=5",
    "Pramana-Nyaya-Dharma & Tests",
    "Side-by-Side Letter Inspector",
    "Cross-Domain & Critic-Repair (Sem 4)",
])

with tab_rq:
    st.subheader("Ph.D. Research Questions, Hypotheses & Empirical Findings")

    cross_csv = COMP_DIR / "cross_llm_summary_top5.csv"
    abl_csv = COMP_DIR / "llama31_k3_vs_k5_ablation.csv"
    cross_df = pd.read_csv(cross_csv) if cross_csv.exists() else pd.DataFrame()
    abl_df = pd.read_csv(abl_csv) if abl_csv.exists() else pd.DataFrame()

    tests = hyp_json.get("tests", {})
    h1_t = tests.get("H1_dual_agent_en_kendall_vs_zero", {})
    h1_cmp = tests.get("H1_dual_agent_vs_raw_llm", {})
    h2_en = tests.get("H2_dual_agent_en_alignment", {})
    h2_hi = tests.get("H2_dual_agent_hi_alignment", {})

    # ---- RQ1 Card ----
    st.markdown(
        "<div class='rq-card' style='border-left-color:#4338ca;'>"
        "<div class='rq-badge' style='background:#e0e7ff; color:#3730a3;'>Research Question 1 (RQ1) &bull; Epistemic Grounding &amp; Rank Fidelity</div>"
        "<div class='rq-question'>\"How to automatically translate post-hoc mathematical explainability vectors (SHAP) into human-readable RBI-compliant regulatory text without producing semantic or computational hallucinations?\"</div>"
        "<div class='rq-hyp'>"
        "<b>H<sub>01</sub> (Null):</b> SHAP feature-importance rankings do not significantly correlate with the localized LLM Compliance Agent narrative.<br>"
        "<b>H<sub>1</sub> (Alternate):</b> An edge-deployed compliance agent constrained by SHAP inputs exhibits a statistically significant positive rank correlation with the underlying ML model and removes algorithmic hallucination."
        "</div>"
        "</div>",
        unsafe_allow_html=True,
    )

    if not cross_df.empty:
        rq1_raw = cross_df[cross_df["arm"] == "arm_a_raw_llm"][
            ["llm_model", "n_notices", "her_rate", "avg_unsupported", "kendall_tau", "rbi_score"]
        ].rename(columns={
            "llm_model": "Agentic LLM",
            "n_notices": "n",
            "her_rate": "Raw HER",
            "avg_unsupported": "Raw Unsupported/Notice",
            "kendall_tau": "Raw Kendall Tau",
            "rbi_score": "Raw RBI Score",
        })
        rq1_dual = cross_df[(cross_df["arm"] == "arm_c_dual_agent") & (cross_df["language"] == "en")][
            ["llm_model", "her_rate", "avg_unsupported", "kendall_tau", "feature_precision", "feature_recall", "rbi_score"]
        ].rename(columns={
            "llm_model": "Agentic LLM",
            "her_rate": "Dual-Agent HER (EN)",
            "avg_unsupported": "Dual-Agent Unsupported",
            "kendall_tau": "Dual-Agent Kendall Tau",
            "feature_precision": "Precision",
            "feature_recall": "Recall",
            "rbi_score": "Dual-Agent RBI (EN)",
        })
        rq1_table = rq1_raw.merge(rq1_dual, on="Agentic LLM")
        st.markdown("**RQ1 Cross-LLM Evidence (`n = 1,000` Rejected Home Credit Applications at `SHAP = 5`, English):**")
        st.dataframe(rq1_table, use_container_width=True, hide_index=True)

    st.success(
        f"**RQ1 Finding ({selected_model_label} Active Verdict):** Null Hypothesis **H0_1 REJECTED** (`alpha = 0.01`). "
        f"Unconstrained Raw LLMs hallucinated on **100.0%** of notices (Kendall's tau <= 0.036 across all 3 models). "
        f"Constraining **{selected_model_label}** via the Pramana SHAP Lock cut EN HER from **{h1_cmp.get('raw_llm_her', 1.0):.3f}** "
        f"to **{h1_cmp.get('dual_agent_her', 0.0):.3f}** (Fisher `p = {h1_cmp.get('her_fisher_p_value', 0.0):.2e}`) "
        f"and lifted Kendall's tau to **{h1_t.get('mean_kendall_tau', 0.0):.4f}** (Wilcoxon `p = {h1_t.get('p_value', 0.0):.2e}`)."
    )

    st.write("")

    # ---- RQ2 Card ----
    st.markdown(
        "<div class='rq-card' style='border-left-color:#0f766e;'>"
        "<div class='rq-badge' style='background:#ccfbf1; color:#0f766e;'>Research Question 2 (RQ2) &bull; Bilingual Fidelity (EN &amp; HI) &amp; Data Sovereignty</div>"
        "<div class='rq-question'>\"Can SHAP-guided financial narratives preserve mathematical fidelity and regulatory conformity when generated in English and Hindi borrower-facing outputs?\"</div>"
        "<div class='rq-hyp'>"
        "<b>H<sub>02</sub> (Null):</b> A localized API-independent multi-agent workflow cannot achieve high linguistic accuracy (ROUGE-L) and RBI conformity across English and Hindi.<br>"
        "<b>H<sub>2</sub> (Alternate):</b> A local hardware multi-agent pipeline generates RBI-compliant English &amp; Hindi notices with high linguistic accuracy (ROUGE-L / STS), mathematical fidelity, and 100% data sovereignty."
        "</div>"
        "</div>",
        unsafe_allow_html=True,
    )

    if not cross_df.empty:
        rq2_table = cross_df[cross_df["arm"] == "arm_c_dual_agent"][
            ["llm_model", "language", "n_notices", "her_rate", "kendall_tau", "rouge_l", "sts", "rbi_score", "protected_violations", "avg_latency_sec"]
        ].rename(columns={
            "llm_model": "Agentic LLM",
            "language": "Lang",
            "n_notices": "n",
            "her_rate": "HER",
            "kendall_tau": "Kendall Tau",
            "rouge_l": "ROUGE-L",
            "sts": "Multilingual STS",
            "rbi_score": "RBI Compliance",
            "protected_violations": "Protected Attr Leaks",
            "avg_latency_sec": "Latency (s)",
        })
        st.markdown("**RQ2 Bilingual Evidence (`arm_c_dual_agent`, Local Ollama Zero-API Execution, `SHAP = 5`):**")
        st.dataframe(rq2_table, use_container_width=True, hide_index=True)

    c_rq_a, c_rq_b = st.columns(2)
    with c_rq_a:
        st.info(
            f"**Active Model Bilingual Audit ({selected_model_label}):**\n\n"
            f"- **English (EN):** Kendall's tau = `{h2_en.get('mean_kendall_tau', 0):.4f}` | ROUGE-L = `{h2_en.get('mean_rouge_l', 0):.4f}` | "
            f"STS = `{h2_en.get('mean_sts', 0):.4f}` | RBI = `{h2_en.get('mean_rbi_score', 0):.4f}`\n"
            f"- **Hindi (HI):** Kendall's tau = `{h2_hi.get('mean_kendall_tau', 0):.4f}` | ROUGE-L = `{h2_hi.get('mean_rouge_l', 0):.4f}` | "
            f"STS = `{h2_hi.get('mean_sts', 0):.4f}` | RBI = `{h2_hi.get('mean_rbi_score', 0):.4f}`"
        )
    with c_rq_b:
        st.warning(
            "**Key Cross-LLM Thesis Discovery (English vs. Hindi):**\n\n"
            "- **Llama-3.1-8B supports H2 across BOTH languages** (EN RBI `0.9973`, HI RBI `0.9708`, HI Kendall tau `0.9945`, ROUGE-L `0.6350`; at `K=3` HI reaches RBI `0.9968`, HER `0.104`).\n"
            "- **Qwen2.5-7B & Mistral-7B succeed in EN (`RBI >= 0.994`) but degrade in Hindi Devanagari** (HI RBI `0.5512` & `0.3856`; HER `0.572` & `0.589`), proving LLM selection matters critically for vernacular BFSI inclusion."
        )

    if not abl_df.empty:
        with st.expander("Supporting Ablation Evidence: SHAP Granularity K = 3 vs. K = 5 (Llama-3.1-8B, n = 1,000)"):
            st.dataframe(abl_df, use_container_width=True, hide_index=True)
            st.caption(
                "Finding: Top-3 SHAP minimizes Hindi hallucination (HER 0.104 vs 0.207) and latency (22.3s vs 27.1s), "
                "while Top-5 SHAP maintains tau >= 0.9845 and high EN RBI conformity (0.9973) with richer multi-factor coverage."
            )

    st.markdown(
        f"<div class='rq-card' style='border-left-color:#d97706; margin-top:0.5rem;'>"
        f"<div class='rq-badge' style='background:#fef3c7; color:#b45309;'>Stage 1 Underwriter Foundation &bull; Home Credit (307,511 Applications)</div>"
        f"<div class='rq-hyp' style='background:#ffffff; border:none; padding:0;'>"
        f"Primary exact TreeSHAP underwriter (<b>{top_uw['model']}</b>) achieved <b>ROC-AUC = {top_uw['roc_auc']:.4f}</b>, "
        f"<b>Gini = {top_uw['gini']:.4f}</b>, <b>KS = {top_uw['ks_stat']:.4f}</b>, <b>PR-AUC = {top_uw['pr_auc']:.4f}</b>, "
        f"and <b>Top-10% Lift = {top_uw['lift_top10_pct']:.2f}x</b> (capturing <b>{top_uw['capture_top20_pct']*100:.2f}%</b> of defaults in the top 20% risk band), "
        f"outperforming Logistic Regression (AUC 0.7669), MLP (0.7655), and Random Forest (0.7586)."
        f"</div>"
        f"</div>",
        unsafe_allow_html=True,
    )

with tab1:
    st.subheader("Chapter 4: Multi-Model Underwriter Agent Benchmark (Home Credit, 307,511 Loans)")
    st.dataframe(bench_df, use_container_width=True, hide_index=True)
    fig1 = active_dir / "figures" / "fig1_underwriter_model_benchmark.png"
    if fig1.exists():
        st.image(str(fig1), caption="Underwriter Multi-Model ROC-AUC & PR-AUC Benchmark", use_container_width=True)

with tab2:
    st.subheader("Chapter 6: Cross-LLM Comparison (Llama-3.1-8B vs. Qwen2.5-7B vs. Mistral-7B at SHAP = 5)")
    cross_csv = COMP_DIR / "cross_llm_summary_top5.csv"
    if cross_csv.exists():
        cross_df = pd.read_csv(cross_csv)
        st.dataframe(cross_df[cross_df["arm"] == "arm_c_dual_agent"], use_container_width=True, hide_index=True)
    fig3 = COMP_DIR / "fig3_cross_llm_en_hi_comparison.png"
    if fig3.exists():
        st.image(str(fig3), caption="Cross-LLM Dual-Agent Performance: English vs. Hindi (n = 1,000 Loans Each)", use_container_width=True)
    abl_csv = COMP_DIR / "llama31_k3_vs_k5_ablation.csv"
    if abl_csv.exists():
        st.subheader("Llama-3.1-8B Ablation Study: SHAP K = 3 vs. K = 5")
        st.dataframe(pd.read_csv(abl_csv), use_container_width=True, hide_index=True)

with tab3:
    st.subheader(f"Aggregate Audit Metrics — {selected_model_label}")
    st.dataframe(summary_df, use_container_width=True, hide_index=True)
    fig2 = active_dir / "figures" / "fig2_pramana_nyaya_dharma_comparison.png"
    if fig2.exists():
        st.image(str(fig2), caption="Pramana-Nyaya-Dharma Metrics Across Experimental Arms", use_container_width=True)
    st.subheader("Statistical Hypothesis Test Results (alpha = 0.01)")
    st.json(hyp_json)

with tab4:
    app_ids = sorted(locks.keys())
    selected_id = st.selectbox("Select Rejected Application ID", app_ids)
    lock = locks[selected_id]

    col_meta, col_shap = st.columns([1, 2.2])
    with col_meta:
        st.markdown(f"**Active LLM:** `{selected_model_label}`")
        st.markdown(f"**Underwriter Model:** `{lock['underwriter_model']}`")
        st.markdown(f"**Predicted Default Prob:** `{lock['predicted_default_prob']}`")
        st.markdown(f"**Outcome Bucket:** `{lock['outcome_bucket']}`")
    with col_shap:
        factors = lock.get("top_5_adverse_shap") or lock.get("top_3_adverse_shap", [])
        st.markdown(f"**Pramana Epistemic Lock (Top-{len(factors)} Adverse SHAP Factors):**")
        st.dataframe(pd.DataFrame(factors)[["rank", "feature", "raw_value", "shap_value", "en_label"]], use_container_width=True, hide_index=True)

    st.divider()
    sub_audit = audit_df[audit_df["application_id"] == selected_id]
    st.dataframe(
        sub_audit[["arm", "language", "pramana_hallucinated", "nyaya_kendall_tau", "nyaya_feature_recall", "dharma_rouge_l", "dharma_sts", "rbi_compliance_score"]],
        use_container_width=True,
        hide_index=True,
    )

    c1, c2, c3 = st.columns(3)
    for col, (arm, lang, title, badge_color) in zip(
        [c1, c2, c3],
        [
            ("arm_a_raw_llm", "en", "Arm A: Raw Unconstrained LLM (EN)", "#dc2626"),
            ("arm_c_dual_agent", "en", "Arm C: Dual-Agent Compliance (EN)", "#1b4372"),
            ("arm_c_dual_agent", "hi", "Arm C: Dual-Agent Compliance (HI)", "#059669"),
        ],
    ):
        with col:
            st.markdown(
                f"<div style='border-left:4px solid {badge_color}; padding-left:0.5rem; font-weight:700; margin-bottom:0.35rem;'>{title}</div>",
                unsafe_allow_html=True,
            )
            rec = notices.get((selected_id, arm, lang))
            st.text_area(
                title,
                value=rec["notice_text"] if rec else "Not generated",
                height=380,
                label_visibility="collapsed",
                key=f"{selected_model_label}_{selected_id}_{arm}_{lang}",
            )

with tab5:
    st.subheader("Semester 4: Cross-Domain Generalizability & Closed-Loop Critic–Repair (Llama-3.1-8B, SHAP = 5)")

    if not SEM4_V2_DIR.exists() and not SEM4_V1_DIR.exists():
        st.info("No Semester 4 outputs found in `results_sem4/` or `results_sem4_v2/`.")
    else:
        s1, s2, s3, s4 = st.columns(4)
        with s1:
            st.markdown(
                "<div class='kpi-card' style='border-top-color:#0284c7;'>"
                "<div class='kpi-label'>German Credit (HI Critic v2)</div>"
                "<div class='kpi-value'>0.0000 HER</div>"
                "<div class='kpi-foot'>Open-Loop <b>0.0870</b> &rarr; Closed-Loop <b>0.0000</b> (0/92 leaks)</div>"
                "</div>",
                unsafe_allow_html=True,
            )
        with s2:
            st.markdown(
                "<div class='kpi-card' style='border-top-color:#059669;'>"
                "<div class='kpi-label'>LendingClub (n=500, Critic v2)</div>"
                "<div class='kpi-value'>0.108 EN / 0.042 HI</div>"
                "<div class='kpi-foot'>v1 0.174/0.170 &bull; EN RBI <b>1.0000</b> &bull; &tau; &ge; <b>0.982</b></div>"
                "</div>",
                unsafe_allow_html=True,
            )
        with s3:
            st.markdown(
                "<div class='kpi-card' style='border-top-color:#7c3aed;'>"
                "<div class='kpi-label'>Prompt Perturbation (Critic v2)</div>"
                "<div class='kpi-value'>0.0000–0.0400 EN HER</div>"
                "<div class='kpi-foot'>HI Canonical HER: <b>0.2200 &rarr; 0.0400</b> (&minus;81.8%)</div>"
                "</div>",
                unsafe_allow_html=True,
            )
        with s4:
            st.markdown(
                "<div class='kpi-card' style='border-top-color:#dc2626;'>"
                "<div class='kpi-label'>Stress Privacy Guard (800 Evals)</div>"
                "<div class='kpi-value'>0 Protected Leaks</div>"
                "<div class='kpi-foot'>Missing-value HI HER: <b>0.0000</b> (n=35) &bull; &tau; = <b>1.000</b></div>"
                "</div>",
                unsafe_allow_html=True,
            )

        st.write("")
        st.markdown("### 1. Cross-Ecosystem Credit Validation (`LendingClub` US P2P &amp; `German Credit` European Scorecard)")
        ds_col1, ds_col2 = st.columns(2)
        with ds_col1:
            ds_choice = st.selectbox(
                "Select Secondary Credit Ecosystem",
                ["LendingClub (300k Stratified, n=500)", "German Credit (OpenML, n=92)"],
                key="sem4_ds_select",
            )
        with ds_col2:
            gate_choice = st.selectbox(
                "Compare Architecture Generation",
                ["v2: Closed-Loop Critic–Repair (results_sem4_v2)", "v1: Open-Loop Single-Pass (results_sem4)"],
                key="sem4_gate_select",
            )

        is_lc = ds_choice.startswith("LendingClub")
        is_v2 = gate_choice.startswith("v2")
        sub_name = ("outputs_lending_club_v2" if is_lc else "outputs_german_credit_v2") if is_v2 else ("outputs_lending_club" if is_lc else "outputs_german_credit")
        base_dir = (SEM4_V2_DIR if is_v2 else SEM4_V1_DIR) / sub_name
        v1_dir = SEM4_V1_DIR / ("outputs_lending_club" if is_lc else "outputs_german_credit")
        v2_dir = SEM4_V2_DIR / ("outputs_lending_club_v2" if is_v2 or True else "outputs_german_credit_v2")
        if not is_lc:
            v2_dir = SEM4_V2_DIR / "outputs_german_credit_v2"

        if (v1_dir / "audit_summary_by_arm.csv").exists() and (v2_dir / "audit_summary_by_arm.csv").exists():
            df_v1_s = pd.read_csv(v1_dir / "audit_summary_by_arm.csv")
            df_v2_s = pd.read_csv(v2_dir / "audit_summary_by_arm.csv")
            c_v1_rows = df_v1_s[df_v1_s["arm"] == "arm_c_dual_agent"].assign(Pipeline="v1 Open-Loop")
            c_v2_rows = df_v2_s[df_v2_s["arm"] == "arm_c_dual_agent"].assign(Pipeline="v2 Closed-Loop Critic")
            cmp_tbl = pd.concat([c_v1_rows, c_v2_rows], ignore_index=True)[
                ["Pipeline", "language", "n_notices", "her_rate", "avg_unsupported", "protected_violations", "kendall_tau", "rbi_score", "rouge_l", "sts", "avg_latency_sec"]
            ]
            st.markdown(f"**Direct Open-Loop vs. Closed-Loop Comparison (`{'LendingClub' if is_lc else 'German Credit'}` Dual-Agent Arm C):**")
            st.dataframe(cmp_tbl, use_container_width=True, hide_index=True)

        if base_dir.exists():
            c_left, c_right = st.columns(2)
            with c_left:
                if (base_dir / "underwriter_benchmark.csv").exists():
                    st.markdown("**Stage 1 Cross-Domain Underwriter Benchmark:**")
                    st.dataframe(pd.read_csv(base_dir / "underwriter_benchmark.csv"), use_container_width=True, hide_index=True)
            with c_right:
                if (base_dir / "audit_summary_by_arm.csv").exists():
                    st.markdown("**All Experimental Arms Summary:**")
                    st.dataframe(pd.read_csv(base_dir / "audit_summary_by_arm.csv"), use_container_width=True, hide_index=True)

            f_col1, f_col2 = st.columns(2)
            with f_col1:
                fig_uw = base_dir / "figures" / "fig1_underwriter_model_benchmark.png"
                if fig_uw.exists():
                    st.image(str(fig_uw), caption="Cross-Domain Underwriter Benchmark", use_container_width=True)
            with f_col2:
                fig_pnd = base_dir / "figures" / "fig2_pramana_nyaya_dharma_comparison.png"
                if fig_pnd.exists():
                    st.image(str(fig_pnd), caption="Cross-Domain Pramana-Nyaya-Dharma Comparison", use_container_width=True)

            if (base_dir / "hypothesis_test_results.json").exists():
                with st.expander("View Cross-Domain Hypothesis Test JSON"):
                    with open(base_dir / "hypothesis_test_results.json", "r", encoding="utf-8") as fh:
                        st.json(json.load(fh))

        st.divider()
        st.markdown("### 2. Automated Prompt-Perturbation, Temperature (`0.0` vs. `0.3`) & Missing-Value Stress (`05_prompt_sensitivity_audit.py`)")
        sen_v2_dir = SEM4_V2_DIR / "outputs_sem4_sensitivity_v2"
        sen_v1_dir = SEM4_V1_DIR / "outputs_sem4_sensitivity"
        if (sen_v2_dir / "prompt_sensitivity_summary.csv").exists():
            st.markdown("**v2 Exact Top-5 Paired Open-Loop vs. Closed-Loop Sensitivity (`n = 50` Stratified Loans = `800` Evals):**")
            st.dataframe(pd.read_csv(sen_v2_dir / "prompt_sensitivity_summary.csv"), use_container_width=True, hide_index=True)

            m_col1, m_col2 = st.columns([2.2, 1])
            with m_col1:
                if (sen_v2_dir / "missing_value_stress_summary.csv").exists():
                    st.markdown("**Missing-Value Edge-Case Stress Slice (`has_missing_feature = 1`, `n = 35` vs `has_missing_feature = 0`, `n = 15`):**")
                    st.dataframe(pd.read_csv(sen_v2_dir / "missing_value_stress_summary.csv"), use_container_width=True, hide_index=True)
            with m_col2:
                if (sen_v2_dir / "sensitivity_metadata.json").exists():
                    st.markdown("**Hardware Determinism Check (`temp=0.0`):**")
                    with open(sen_v2_dir / "sensitivity_metadata.json", "r", encoding="utf-8") as fm:
                        st.json(json.load(fm))
        if (sen_v1_dir / "prompt_sensitivity_summary.csv").exists():
            with st.expander("Legacy v1 Baseline Sensitivity Audit (n = 100 Loans, Stale-Lock Diagnostic)"):
                st.dataframe(pd.read_csv(sen_v1_dir / "prompt_sensitivity_summary.csv"), use_container_width=True, hide_index=True)
