
import streamlit as st
from threat_analyzer import analyze_indicator
from demo_scenarios import SCENARIOS

st.set_page_config(
    page_title="BANK-SENTINEL ANSI",
    page_icon="🛡️",
    layout="wide"
)

if "lang" not in st.session_state:
    st.session_state.lang = "ar"

if "events" not in st.session_state:
    st.session_state.events = []

if "reviewed_memory" not in st.session_state:
    st.session_state.reviewed_memory = []

LANG = st.session_state.lang

TEXT = {
    "ar": {
        "title": "BANK-SENTINEL ANSI",
        "subtitle": "منصة تجريبية للاستخبارات الأمنية والمرونة المصرفية",
        "demo": "نموذج تجريبي ببيانات اصطناعية فقط. لا يتصل ببنك حقيقي ولا يراقب معاملات فعلية.",
        "language": "لغة الواجهة",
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
    },
    "en": {
        "title": "BANK-SENTINEL ANSI",
        "subtitle": "Experimental Banking Threat Intelligence & Resilience Platform",
        "demo": "Synthetic-data demo only. It does not connect to a real bank or monitor real transactions.",
        "language": "Interface language",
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
    }
}


def t(key):
    return TEXT[LANG][key]


with st.sidebar:
    st.selectbox(
        t("language"),
        options=["العربية", "English"],
        index=0 if LANG == "ar" else 1,
        key="language_picker",
        on_change=lambda: setattr(
            st.session_state,
            "lang",
            "ar" if st.session_state.language_picker == "العربية" else "en"
        )
    )

    page = st.radio(
        t("dashboard"),
        [t("threat"), t("memory")]
    )


st.title("🛡️ " + t("title"))
st.caption(t("subtitle"))
st.warning(t("demo"))


if page == t("threat"):

    st.subheader(t("threat"))

    names = [
        s["name_ar"] if LANG == "ar" else s["name_en"]
        for s in SCENARIOS
    ]

    selected = st.selectbox(
        t("scenario"),
        range(len(SCENARIOS)),
        format_func=lambda i: names[i]
    )

    scenario = SCENARIOS[selected]

    left, right = st.columns(2)

    with left:
        st.markdown("**" + t("evidence") + "**")

        evidence = (
            scenario["evidence_ar"]
            if LANG == "ar"
            else scenario["evidence_en"]
        )

        for item in evidence:
            st.write("• " + item)

    with right:
        st.markdown(
            "**" + ("وصف السيناريو" if LANG == "ar" else "Scenario description") + "**"
        )

        st.write(
            scenario["description_ar"]
            if LANG == "ar"
            else scenario["description_en"]
        )

    if st.button(t("run"), type="primary", use_container_width=True):

        result = analyze_indicator(scenario)

        st.session_state.current_result = result
        st.session_state.current_scenario = selected

        st.session_state.events.append({
            "scenario_id": scenario["id"],
            "score": result["score"]
        })

    if "current_result" in st.session_state:

        result = st.session_state.current_result

        st.divider()
        st.subheader(t("result"))

        level_key = result["level"]
        level = t(level_key)

        c1, c2 = st.columns(2)

        c1.metric(
            t("score"),
            f'{result["score"]}/100'
        )

        c2.metric(
            t("risk"),
            level
        )

        st.markdown("**" + t("reason") + "**")

        reasons = (
            result["reasons_ar"]
            if LANG == "ar"
            else result["reasons_en"]
        )

        for reason in reasons:
            st.write("• " + reason)

        st.markdown("**" + t("recommendation") + "**")

        st.info(
            result["recommendation_ar"]
            if LANG == "ar"
            else result["recommendation_en"]
        )

        st.subheader(t("review"))

        outcome = st.radio(
            t("outcome"),
            [
                t("confirmed"),
                t("false"),
                t("uncertain")
            ],
            horizontal=True
        )

        if st.button(t("mark")):

            st.session_state.reviewed_memory.append({
                "scenario_id": SCENARIOS[
                    st.session_state.current_scenario
                ]["id"],
                "score": result["score"],
                "outcome": outcome
            })

            st.success(t("saved"))

else:

    st.subheader(t("memory"))

    st.metric(
        t("events"),
        len(st.session_state.events)
    )

    st.metric(
        t("memory_count"),
        len(st.session_state.reviewed_memory)
    )

    if st.session_state.reviewed_memory:

        st.dataframe(
            st.session_state.reviewed_memory,
            use_container_width=True
        )

    else:

        st.info(
            "لا توجد مراجعات مسجلة بعد."
            if LANG == "ar"
            else "No human reviews recorded yet."
        )


st.divider()

st.caption(
    "BANK-SENTINEL ANSI 1.0 | Prototype build | Human review required"
)

