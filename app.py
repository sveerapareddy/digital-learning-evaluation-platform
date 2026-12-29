"""Fieldbook • two learning modules and a separate synthetic evaluation."""

from html import escape

import pandas as pd
import streamlit as st

import evaluation as ev
import visuals
from curriculum import LESSONS, worksheet

st.set_page_config(page_title="Fieldbook · Learning studio", page_icon="🌱", layout="wide")
st.html("""
<style>
.stMainBlockContainer {max-width:1110px;padding:3.5rem 2rem 2rem}
.stMain .stVerticalBlock {gap:.85rem}
.stMain h1,.stMain h2,.stMain h3,.fb-logo {font-family:Georgia,serif}
.stMain h2 {font-size:1.85rem;padding:.4rem 0}
.stMain h3 {font-size:1.36rem;padding:.4rem 0}
.fb-logo {display:flex;align-items:center;font-size:1.85rem;font-weight:bold;gap:.6rem;letter-spacing:-.05rem}
.fb-logo i {display:block;width:32px;height:28px;background:#AE441B;clip-path:polygon(0 0,46% 13%,46% 100%,0 86%,0 0,54% 13%,100% 0,100% 86%,54% 100%,54% 13%)}
.fb-small {color:#935021;font-weight:750;font-size:.78rem;letter-spacing:.08em;text-transform:uppercase}
.fb-cover {display:flex;align-items:center;overflow:hidden;background:#152F45;color:#fffaf0;border-radius:15px}
.fb-cover div {padding:1.65rem 2rem;flex:1}
.fb-cover .fb-small {color:#FAD486}
.stMain .fb-cover h1 {font-size:clamp(2rem,4.2vw,2.65rem);line-height:1.22;color:#fffaf0;padding:.44rem 0 .7rem}
.fb-cover p {margin:0;font-size:1.05rem;line-height:1.65;color:#F3F6F4}
.fb-cover img {width:43%;align-self:end}
.fb-diagram {background:#f7f3e9;border-radius:12px;text-align:center;padding:8px}
.fb-diagram img {width:100%;max-width:545px}
.fb-line {background:#e1f1ea;color:#0B534E;padding:.9rem 1.1rem;border-radius:9px;font-weight:650}
.fb-table {font-variant-numeric:tabular-nums;width:100%;font-size:1rem}
.fb-table th,.fb-table td {border:none!important;border-bottom:1px solid #d9dbd5!important;text-align:right;padding:.65rem}
.fb-table th:first-child {text-align:left}
.fb-table thead {background:#F5F0E6}
.fb-wrap {overflow-x:auto}
.stMain :focus-visible {outline:3px solid #06736A;outline-offset:3px}
.stMain [data-testid="stButtonGroup"] [role=group] {flex-wrap:wrap}
@media(max-width:660px) {
.stMainBlockContainer {padding:3.3rem 1.1rem 1.5rem}
.fb-cover {display:block}
.fb-cover div {padding:1.3rem 1.2rem}
.fb-cover img {width:84%;display:block;margin:auto}
.fb-small {letter-spacing:.035em}
.fb-table {font-size:.9rem}
.fb-table th,.fb-table td {padding:.4rem}
}
</style>""")

state = st.session_state
if "db" not in state:
    state.db = ev.connect()
    state.module_id = "garden"
    state.page_id = "lesson"
    state.drafts = {}
    state.rounds = {m: 0 for m in ev.MODULES}
    state.positions = {"length": 6, "width": 2, "distance": 60}

brand, language, mode = st.columns([4, 2, 2], vertical_alignment="center")
brand.html('<div class="fb-logo"><i aria-hidden="true"></i>Fieldbook</div>')
lang = int(language.selectbox("Language / భాష", ["English", "తెలుగు"], key="language",
                              label_visibility="collapsed") == "తెలుగు")


def t(en, te):
    return (en, te)[lang]


plain = mode.toggle(t("Text mode", "వచనం మాత్రమే"), key="plain")
pages = {"lesson": t("Lesson", "పాఠం"), "progress": t("Progress", "పురోగతి"), "educator": t("Educator", "బోధన విశ్లేషణ")}
modules = {k: u["subject"][lang] + " · " + u["title"][lang] for k, u in LESSONS.items()}
nav, selector = st.columns([5, 4], vertical_alignment="center")
view = nav.segmented_control(t("View", "విభాగం"), list(pages), format_func=pages.get,
                             default=state.page_id, key=f"page_{lang}", label_visibility="collapsed")
state.page_id = view or "lesson"
module = selector.selectbox(t("Module", "పాఠం"), list(modules), index=list(modules).index(state.module_id),
                            format_func=modules.get, key=f"module_{lang}", label_visibility="collapsed")
state.module_id = module
unit = LESSONS[module]
records = ev.attempts(state.db, module)
stages = {"pre": t("Before", "ముందు"), "practice": t("Practice", "సాధన"), "post": t("After", "తర్వాత")}
skills = [pair[lang] for pair in unit["skills"]]


def band(message):
    st.html(f'<div class="fb-line" lang="{("en", "te")[lang]}">{escape(message)}</div>')


def table(headers, rows, label):
    """Semantic HTML table also acts as the chart's text alternative."""
    head = "".join(f'<th scope="col">{escape(h)}</th>' for h in headers)
    body = ""
    for first, *values in rows:
        values = "".join(f"<td>{escape(str(v))}</td>" for v in values)
        body += f'<tr><th scope="row">{escape(first)}</th>{values}</tr>'
    st.html(f'<div class="fb-wrap"><table class="fb-table" aria-label="{escape(label)}">'
            f'<thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>')


def chart(categories, scores, title):
    if plain:
        return
    import plotly.graph_objects as go
    fig = go.Figure()
    for (name, values), color in zip(scores.items(), ["#AE441B", "#06736A", "#244765"]):
        fig.add_bar(x=categories, y=values, name=name, marker_color=color,
                    text=[f"{val:.2f}".rstrip("0").rstrip(".") for val in values],
                    textposition="outside", cliponaxis=False)
    fig.update_layout(height=248, barmode="group", bargap=.42, bargroupgap=.08,
                      margin=dict(t=32, b=5, l=4, r=4), showlegend=len(scores) > 1,
                      legend=dict(orientation="h", y=-.19), font=dict(color="#152C40", size=14),
                      yaxis=dict(range=[0, 3.35], dtick=1, title=title, gridcolor="#DADADA"),
                      plot_bgcolor="#FFFCF6", paper_bgcolor="#FFFCF6", dragmode=False)
    st.plotly_chart(fig, theme=None, config={"displayModeBar": False, "scrollZoom": False})


def experiment():
    st.header(t("Try a prediction", "ముందు ఊహించండి"))
    st.write(unit["experiment"][lang])
    left, right = st.columns([2, 3], gap="large")
    with left:
        pos = state.positions
        if module == "garden":
            a = pos["length"] = st.slider(t("Length (m)", "పొడవు (m)"), 2, 8, pos["length"], key="length")
            b = pos["width"] = st.slider(t("Width (m)", "వెడల్పు (m)"), 1, 5, pos["width"], key="width")
            desc = t(f"{a} × {b} = {a*b} m² of land. Fence length is 2 × ({a} + {b}) = {2*(a+b)} m.",
                     f"వైశాల్యం {a} × {b} = {a*b} m². కంచె పొడవు 2 × ({a} + {b}) = {2*(a+b)} m.")
        else:
            d = pos["distance"] = st.slider(t("Light to card (cm)", "దీపం నుంచి అట్ట దూరం (cm)"),
                                            30, 90, pos["distance"], 10, key="distance")
            st.write(t("A 10 cm card stands between a point light and a wall 120 cm away.",
                       "బిందు కాంతి జనకం నుంచి 120 cm దూరంలో ఉన్న గోడకు మధ్య 10 cm ఎత్తు గల అట్ట ఉంది."))
            desc = t(f"At {d} cm the shadow is 10 × 120 ÷ {d} ≈ {1200/d:.1f} cm high.",
                     f"{d} cm దూరంలో నీడ ఎత్తు 10 × 120 ÷ {d} ≈ {1200/d:.1f} cm.")
    with right:
        if not plain:
            drawing = visuals.plot(a, b, desc) if module == "garden" else visuals.rays(d, desc)
            st.html(f'<div class="fb-diagram">{drawing}</div>')
        band(desc)
    for skill, pair in zip(skills, unit["ideas"]):
        st.write(f"**{skill}**  ·  {pair[lang]}")
    st.caption(t("On paper", "కాగితంపై") + " · " + unit["paper"][lang])


def remember(key, draft):
    state.drafts[draft] = state[key]


def assessment(stage):
    st.subheader(t("Three questions", "మూడు ప్రశ్నలు") + "  ·  " + stages[stage])
    picks = []
    for i, q in enumerate(unit[stage]):
        draft = (module, stage, i)
        key = f"{module}_{stage}_{i}_{lang}_{state.rounds[module]}"
        labels = [option[lang] for option in q.options]
        pick = st.radio(f"{i+1}. {q.prompt[lang]}", range(3), index=state.drafts.get(draft),
                        format_func=labels.__getitem__, horizontal=True, key=key,
                        on_change=remember, args=(key, draft))
        picks.append(pick)
    if st.button(t("Check my answers", "సమాధానాలు చూడండి"), type="primary", key="submit"):
        if None in picks:
            st.warning(t("Choose one answer for each question.", "ప్రతి ప్రశ్నకు ఒక సమాధానం ఎంచుకోండి."))
        else:
            ev.save(state.db, module, stage, picks)
            st.rerun()


def feedback(stage):
    count = sum(c for _, c in records[stage])
    st.subheader(f"{stages[stage]}   ·   {count} / 3")
    for i, (pick, correct) in enumerate(records[stage]):
        q = unit[stage][i]
        st.write(f"**{i+1}. {q.prompt[lang]}**")
        verdict = t("Correct", "సరైంది") if correct else t("Revisit", "మళ్లీ చూడండి")
        st.write(f"{verdict} · {q.options[pick][lang]} → **{q.options[q.answer][lang]}**. {q.why[lang]}")


def lesson():
    tag = unit["subject"][lang] + "   /   " + t("Grades 6–8", "6–8 తరగతులు")
    art = "" if plain or records else visuals.cover(module)
    st.html(f'<section class="fb-cover" lang="{("en","te")[lang]}"><div>'
            f'<span class="fb-small">{tag}</span><h1>{unit["title"][lang]}</h1>'
            f'<p>{unit["goal"][lang]}</p></div>{art}</section>')
    done = len(records)
    captions = [t("Start with what you know", "మీకు తెలిసిన వాటితో మొదలుపెట్టండి"),
                t("Explore and practise", "పరిశీలించి సాధన చేయండి"),
                t("Check your understanding", "మీ అవగాహనను పరీక్షించండి"),
                t("Review your results", "ఫలితాలను పరిశీలించండి")]
    band(f"{done} / 3  ·  " + t("checks complete", "పరీక్షలు పూర్తయ్యాయి") + "    —    " + captions[done])
    if done == 0:
        st.caption(t("Try these before reading the lesson. You can review the answers after the final check.",
                     "పాఠం చదివే ముందు ప్రయత్నించండి. చివరి పరీక్ష తర్వాత సమాధానాలు చూడవచ్చు."))
    if done == 1:
        experiment()
    if done == 2:
        feedback("practice")
        st.divider()
    if done < 3:
        assessment(ev.STAGES[done])
    else:
        progress()
        with st.expander(t("Reopen the experiment", "ప్రయోగాన్ని మళ్లీ చూడండి")):
            experiment()


def progress():
    if state.page_id == "progress":
        st.title(t("Your progress", "మీ పురోగతి"))
        st.write(unit["title"][lang])
    if not records:
        st.info(t("Complete the first three questions in Lesson to see results here.",
                  "ఫలితాల కోసం పాఠంలో మొదటి మూడు ప్రశ్నలకు సమాధానాలు ఇవ్వండి."))
        return
    scores = {key: sum(c for _, c in rows) for key, rows in records.items()}
    chart([stages[k] for k in scores], {t("Score", "స్కోరు"): list(scores.values())}, t("Points", "పాయింట్లు"))
    yes, no = t("Correct", "సరైంది"), t("Review", "సమీక్ష")
    rows = [[name] + [yes if values[i][1] else no for values in records.values()] for i, name in enumerate(skills)]
    rows.append([t("Score", "స్కోరు")] + [f"{s}/3" for s in scores.values()])
    headers = [t("Skill", "నైపుణ్యం")] + [stages[k] for k in records]
    table(headers, rows, t("Results by skill", "నైపుణ్యం వారీగా ఫలితాలు"))
    latest = list(records)[-1]
    gaps = [skills[i] for i, (_, c) in enumerate(records[latest]) if not c]
    if "post" in scores:
        change = scores["post"] - scores["pre"]
        st.write(t(f"Change from before to after: {change:+d} points. Each skill has just one item per check.",
                   f"మొదటి, చివరి పరీక్షల మధ్య తేడా {change:+d} పాయింట్లు. ఒక్కో నైపుణ్యానికి ఒక్కో ప్రశ్న మాత్రమే ఉంది."))
    st.write(t("Revisit", "మళ్లీ చూడండి") + " · " + ", ".join(gaps) if gaps else
             t("Explain your reasoning to a partner.", "మీ ఆలోచనను మరొకరికి వివరించండి."))
    for stage in records:
        if stage == "practice" or "post" in records:
            with st.expander(t("Review", "సమీక్ష") + " · " + stages[stage]):
                feedback(stage)
    st.download_button(t("Save results", "ఫలితాలను భద్రపరచండి"),
                       pd.DataFrame(rows, columns=headers).to_csv(index=False).encode("utf-8-sig"),
                       f"fieldbook-{module}.csv", "text/csv")


def educator():
    summary, skills_df, delta, interval, bounds = ev.evaluate(module)
    arm = {"read": t("Read first", "ముందు చదవడం"), "predict": t("Predict first", "ముందు ఊహించడం")}
    band(t("SIMULATED DATA   ·   160 fictional learners   ·   No classroom results",
           "నమూనా డేటా   ·   160 మంది కల్పిత విద్యార్థులు   ·   నిజమైన తరగతి ఫలితాలు కావు"))
    st.title(t("Does the order matter?", "బోధన క్రమం ముఖ్యమా?"))
    st.write(t("Compare reading an explanation first with making a prediction first. The simulation builds in an advantage for prediction. Only paired scores enter the chart.",
               "ముందు వివరణ చదవడం, ముందే ఊహించడం అనే రెండు పద్ధతులను పోల్చండి. ఊహించే పద్ధతికి నమూనాలోనే ప్రయోజనం ఇచ్చాం. రెండు పరీక్షలూ రాసిన వారి ఫలితాలే గ్రాఫ్‌లో ఉన్నాయి."))
    a, b = st.columns([1.4, 1], gap="large")
    with a:
        st.subheader(t("Mean score out of 3", "3 పాయింట్లకు సగటు"))
        chart(list(arm.values()), {stages["pre"]: summary.pre, stages["post"]: summary.post},
              t("Points", "పాయింట్లు"))
        table([t("Strategy", "పద్ధతి"), stages["pre"], stages["post"], t("Gain", "తేడా")],
              [[arm[r.arm], f"{r.pre:.2f}", f"{r.post:.2f}", f"{r.gain:+.2f}"] for r in summary.itertuples()],
              t("Simulated paired means", "నమూనా సగటులు"))
    with b:
        st.subheader(t("Difference in gains", "మార్పుల మధ్య తేడా"))
        st.metric(t("Predict first − Read first", "ముందు ఊహించడం − ముందు చదవడం"), f"{delta:+.2f}")
        st.write(t("95% bootstrap interval", "95% బూట్‌స్ట్రాప్ పరిధి") + f"  **[{interval[0]:+.2f}, {interval[1]:+.2f}]**")
        st.write(t("4,000 resamples of paired learners within each group.",
                   "ప్రతి బృందంలోనూ రెండు పరీక్షలూ రాసిన వారి నుంచి 4,000 సార్లు పునఃనమూనాలు తీసుకున్నాం."))
        for r in summary.itertuples():
            st.write(f"**{arm[r.arm]}**  ·  {r.paired}/{r.assigned} " + t("paired", "జతలు") +
                     f"  ·  {r.missing} " + t("missing", "లేవు"))
        st.caption(t("Points on a three-item check. Displayed values are rounded independently.",
                     "మూడు ప్రశ్నల పరీక్షలో పాయింట్లు. ఒక్కో విలువను విడిగా సవరించాం."))
    st.subheader(t("What if missing scores were extreme?", "లేని స్కోర్లు అతి తక్కువగా లేదా ఎక్కువగా ఉంటే?"))
    st.write(t("Assign every missing post-score in one arm 0 and the other arm 3, then reverse. The possible difference spans zero. This is a sensitivity check, separate from the interval above.",
               "చివరి స్కోరు లేని వారికి ఒక బృందంలో 0, మరొక బృందంలో 3 ఇచ్చి, తర్వాత తారుమారు చేయండి. తేడా సున్నా కూడా కావచ్చు. ఇది పై పరిధికి భిన్నమైన తనిఖీ."))
    band(t("All assigned learners", "మొత్తం కల్పిత విద్యార్థులు") + f"  ·  [{bounds[0]:+.3f}, {bounds[1]:+.3f}]")
    st.subheader(t("Which skill needs another example?", "ఏ నైపుణ్యానికి మరో ఉదాహరణ కావాలి?"))
    st.caption(t("Simulated follow-up · correct answers as a percentage of paired learners per group.",
                 "నమూనా చివరి పరీక్ష · రెండు పరీక్షలూ రాసిన వారిలో సరైన సమాధానాలు ఇచ్చిన వారి శాతం."))
    rates = skills_df.pivot(index="skill", columns="arm", values="post_pct")
    table([t("Skill", "నైపుణ్యం"), *arm.values()],
          [[s, *(f"{rates.loc[i, k]:.1f}%" for k in arm)] for i, s in enumerate(skills)],
          t("Simulated follow-up", "నమూనా చివరి పరీక్ష"))
    worst = skills_df.groupby("skill")[["missed", "paired"]].sum()
    idx = (worst.missed / worst.paired).idxmax()
    st.write(t("Most missed overall", "మొత్తంలో ఎక్కువ తప్పులు") + f"  ·  **{skills[idx]}**  ·  " + unit["ideas"][idx][lang])
    st.caption(t("Use this example to plan a teaching trial. It provides no evidence about real learners.",
                 "బోధనా ప్రయోగాన్ని రూపొందించడానికి మాత్రమే ఈ ఉదాహరణను వాడండి. నిజమైన విద్యార్థులపై ఆధారాలు ఇవ్వదు."))
    st.download_button(t("Save simulated summary", "నమూనా ఫలితాలను భద్రపరచండి"),
                       summary.assign(module=module, simulated=True).to_csv(index=False),
                       f"simulated-{module}.csv", "text/csv")


if state.page_id == "educator":
    educator()
else:
    if state.page_id == "lesson":
        lesson()
    else:
        progress()
    st.divider()
    st.download_button(t("Download offline lesson (.txt)", "ఆఫ్‌లైన్ పాఠాన్ని పొందండి (.txt)"),
                       worksheet(module, lang).encode("utf-8-sig"), f"fieldbook-{module}-{lang}.txt", "text/plain")
    st.caption(t("Includes the lesson, a paper activity and answer key. Your progress lives only in this browser session. Save results in Progress before refreshing.",
                 "పాఠం, కాగితంపై చేయగల పని, సమాధానాలు ఉన్నాయి. ఫలితాలు ఈ సెషన్‌లో మాత్రమే ఉంటాయి. పేజీని మళ్లీ తెరిచే ముందు పురోగతి విభాగంలో వాటిని భద్రపరచండి."))
    if records or any(d[0] == module for d in state.drafts):
        with st.expander(t("Start this module again", "ఈ పాఠాన్ని మళ్లీ మొదలుపెట్టండి")):
            st.write(t("This will erase answers for this module.", "ఈ పాఠం సమాధానాలు తొలగిపోతాయి."))
            if st.button(t("Clear this module", "ఈ పాఠం ఫలితాలు తొలగించండి"), key="clear"):
                ev.clear(state.db, module)
                state.drafts = {k: v for k, v in state.drafts.items() if k[0] != module}
                state.rounds[module] += 1
                st.rerun()
st.caption(t("Fieldbook · Sravani Veerapareddy · AI-assisted prototype · Educator review required",
             "ఫీల్డ్‌బుక్ · శ్రావణి వీరపరెడ్డి · AI సహాయంతో రూపొందించిన నమూనా · ఉపాధ్యాయ సమీక్ష అవసరం"))
