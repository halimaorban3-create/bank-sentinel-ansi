
import streamlit as st

from threat_analyzer import analyze_indicator
from demo_scenarios import SCENARIOS


# ---------------------------------
# Page configuration
# ---------------------------------

st.set_page_config(
    page_title="BANK-SENTINEL ANSI",
    page_icon="🛡️",
    layout="wide"
)


# ---------------------------------
# Session memory
# ---------------------------------

if "events" not in st.session_state:
    st.session_state.events = []

if "reviewed_memory" not in st.session_state:
    st.session_state.reviewed_memory = []

if "current_result" not in st.session_state:
    st.session_state.current_result = None

if "current_scenario" not in st.session_state:
    st.session_state.current_scenario = None


# ---------------------------------
# Language selection
# ---------------------------------

if "lang" not in st.session_state:
    st.session_state.lang = "ar"

with st.sidebar:
    language = st.selectbox(
        "لغة الواجهة / Interface Language",
        ["العربية", "English"],
        index=0 if st.session_state.lang == "ar" else 1
    )

    st.session_state.lang = (
        "ar" if language == "العربية" else "en"
    )

LANG = st.session_state.lang


# ---------------------------------
# Interface translations
# ---------------------------------

TEXT = {
    "ar": {
        "title": "BANK-SENTINEL ANSI",
        "subtitle": "منصة تجريبية للاستخبارات الأمنية والمرونة المصرفية",
        "demo": "نموذج تجريبي ببيانات اصطناعية فقط. لا يتصل ببنك حقيقي ولا يراقب معاملات فعلية.",
        "dashboard": "لوحة التحكم",
        "threat": "استخبارات التهديدات",
        "memory": "ذاكرة ANSI",
        "scenario": "اختر سيناريو تجريبياً",
        "run": "تحليل المؤشر",
        "result": "نتيجة التحليل",
        "risk": "مستوى المخاطر",
        "score": "درجة المخاطر",
        "reason": "أسباب التقييم",
        "recommendation": "التوصية المقترحة",
        "evidence": "الأدلة",
        "review": "مراجعة بشرية",
        "mark": "تسجيل نتيجة المراجعة",
        "outcome": "نتيجة المراجعة",
        "confirmed": "مؤشر مؤكد",
        "false": "إنذار غير صحيح",
        "uncertain": "غير حاسم / يحتاج معلومات",
        "saved": "تم تسجيل المراجعة في ذاكرة الجلسة التجريبية.",
        "events": "عدد التحليلات",
        "memory_count": "المراجعات المسجلة",
        "no_result": "اختر سيناريو ثم اضغط تحليل المؤشر.",
        "low": "منخفض",
        "medium": "متوسط",
        "high": "مرتفع",
        "description": "وصف السيناريو",
        "empty": "لا توجد مراجعات مسجلة بعد."
    },

    "en": {
        "title": "BANK-SENTINEL ANSI",
        "subtitle": "Experimental Banking Threat Intelligence & Resilience Platform",
        "demo": "Synthetic-data demo only. It does not connect to a real bank or monitor real transactions.",
        "dashboard": "Dashboard",
        "threat": "Threat Intelligence",
        "memory": "ANSI Memory",
        "scenario": "Select a demo scenario",
        "run": "Analyze Indicator",
        "result": "Analysis Result",
        "risk": "Risk Level",
        "score": "Risk Score",
        "reason": "Assessment Factors",
        "recommendation": "Suggested Recommendation",
        "evidence": "Evidence",
        "review": "Human Review",
        "mark": "Record Review Outcome",
        "outcome": "Review outcome",
        "confirmed": "Confirmed indicator",
        "false": "False positive",
        "uncertain": "Inconclusive / more information needed",
        "saved": "Review recorded in experimental session memory.",
        "events": "Analyses",
        "memory_count": "Recorded reviews",
        "no_result": "Choose a scenario and select Analyze Indicator.",
        "low": "Low",
        "medium": "Medium",
        "high": "High",
        "description": "Scenario description",
        "empty": "No human reviews recorded yet."
    }
}


def t(key):
    return TEXT[LANG][key]


# ---------------------------------
# Main interface
# ---------------------------------

st.title("🛡️ " + t("title"))

st.caption(t("subtitle"))

st.warning(t("demo"))


# ---------------------------------
# Navigation
# ---------------------------------

page = st.sidebar.radio(
    t("dashboard"),
    [t("threat"), t("memory")]
)


# ---------------------------------
# Threat Intelligence
# ---------------------------------

if page == t("threat"):

    st.subheader(t("threat"))

    scenario_names = [
        s["name_ar"] if LANG == "ar" else s["name_en"]
        for s in SCENARIOS
    ]

    selected = st.selectbox(
        t("scenario"),
        range(len(SCENARIOS)),
        format_func=lambda i: scenario_names[i]
    )

    scenario = SCENARIOS[selected]

    left, right = st.columns(2)

    with left:
        st.markdown("### " + t("evidence"))

        evidence = (
            scenario["evidence_ar"]
            if LANG == "ar"
            else scenario["evidence_en"]
        )

        for item in evidence:
            st.write("• " + item)

    with right:
        st.markdown("### " + t("description"))

        description = (
            scenario["description_ar"]
            if LANG == "ar"
            else scenario["description_en"]
        )

        st.write(description)

    if st.button(
        t("run"),
        type="primary",
        use_container_width=True
    ):

        result = analyze_indicator(scenario)

        st.session_state.current_result = result
        st.session_state.current_scenario = selected

        st.session_state.events.append({
            "scenario_id": scenario["id"],
            "score": result["score"]
        })

    # Display analysis result

    if st.session_state.current_result is not None:

        result = st.session_state.current_result

        st.divider()

        st.subheader(t("result"))

        level_key = result["level"]
        level = t(level_key)

        col1, col2 = st.columns(2)

        col1.metric(
            t("score"),
            f'{result["score"]}/100'
        )

        col2.metric(
            t("risk"),
            level
        )

        st.markdown("### " + t("reason"))

        reasons = (
            result["reasons_ar"]
            if LANG == "ar"
            else result["reasons_en"]
        )

        for reason in reasons:
            st.write("• " + reason)

        st.markdown("### " + t("recommendation"))

        recommendation = (
            result["recommendation_ar"]
            if LANG == "ar"
            else result["recommendation_en"]
        )

        st.info(recommendation)

        # Human review

        st.divider()

        st.subheader(t("review"))

        outcomes = [
            t("confirmed"),
            t("false"),
            t("uncertain")
        ]

        outcome = st.radio(
            t("outcome"),
            outcomes,
            horizontal=True
        )

        if st.button(t("mark")):

            memory_entry = {
                "scenario_id": SCENARIOS[
                    st.session_state.current_scenario
                ]["id"],

                "score": result["score"],

                "outcome": outcome
            }

            st.session_state.reviewed_memory.append(
                memory_entry
            )

            st.success(t("saved"))


# ---------------------------------
# ANSI Memory
# ---------------------------------

else:

    st.subheader(t("memory"))

    col1, col2 = st.columns(2)

    col1.metric(
        t("events"),
        len(st.session_state.events)
    )

    col2.metric(
        t("memory_count"),
        len(st.session_state.reviewed_memory)
    )

    if st.session_state.reviewed_memory:

        st.dataframe(
            st.session_state.reviewed_memory,
            use_container_width=True
        )

    else:

        st.info(t("empty"))


# ---------------------------------
# Footer
# ---------------------------------

st.divider()

st.caption(
    "BANK-SENTINEL ANSI 1.0 | Prototype build | Human review required"
)
