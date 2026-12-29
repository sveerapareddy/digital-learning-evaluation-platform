"""Original bilingual materials. Each language pair is ordered English, Telugu."""

from typing import NamedTuple


class Item(NamedTuple):
    prompt: tuple[str, str]
    options: tuple[tuple[str, str], ...]
    answer: int
    why: tuple[str, str]


def item(en, te, options, key, why, reason):
    pairs = tuple((x, x) if isinstance(x, str) else x for x in options)
    return Item((en, te), pairs, key, (why, reason))


GARDEN = {
    "subject": ("Mathematics", "గణితం"),
    "title": ("A garden on a grid", "గడులలో తోట"),
    "goal": ("Plan a vegetable plot. Work out how much land to plant and how much fencing to buy.",
             "కూరగాయల తోటకు ఎంత స్థలం కావాలో, ఎంత పొడవు కంచె కొనాలో లెక్కించండి."),
    "skills": [("Area", "వైశాల్యం"), ("Perimeter", "చుట్టుకొలత"), ("Compare plots", "తోటల పోలిక")],
    "ideas": [
        ("A square one metre on each side covers one square metre. Multiply the number of rows by the squares in each row.",
         "ఒక్కో భుజం ఒక మీటరు ఉన్న చతురస్రం వైశాల్యం ఒక చదరపు మీటరు. వరుసల సంఖ్యను ఒక్కో వరుసలోని గడుల సంఖ్యతో గుణించండి."),
        ("A fence follows the outside edge. Count both lengths and both widths, then add them. Use metres for this distance.",
         "కంచె తోట అంచుల వెంట ఉంటుంది. రెండు పొడవులను, రెండు వెడల్పులను కలపండి. ఈ దూరాన్ని మీటర్లలో కొలవండి."),
        ("A 6 × 2 plot and a 4 × 3 plot each cover 12 m². Their fences measure 16 m and 14 m. The same area can have different perimeters.",
         "6 × 2, 4 × 3 కొలతల తోటల వైశాల్యం ఒక్కొక్కటి 12 m². కంచెల పొడవులు 16 m, 14 m. వైశాల్యం ఒకటే అయినా చుట్టుకొలత వేరుగా ఉండవచ్చు."),
    ],
    "experiment": ("Keep the area at 12 m². Can you shorten the fence by changing the shape?",
                   "వైశాల్యాన్ని 12 m² గానే ఉంచి ఆకారం మార్చితే కంచె పొడవు తగ్గుతుందా?"),
    "paper": ("Draw 12 squares in two rows. Rearrange the same squares into three equal rows. Count the exposed edges each time.",
              "12 గడులను రెండు సమాన వరుసలుగా గీయండి. అవే గడులను మూడు సమాన వరుసలుగా గీయండి. ప్రతిసారీ బయట అంచులను లెక్కించండి."),
    "pre": [
        item("How much land does a 5 m by 2 m plot cover?", "5 m పొడవు, 2 m వెడల్పు గల తోట వైశాల్యం ఎంత?",
             ["7 m²", "10 m²", "14 m²"], 1, "Two rows of five squares give 10 m².", "ఒక్కో వరుసలో 5 గడుల చొప్పున 2 వరుసలు ఉంటే 10 m²."),
        item("How much fencing surrounds a 4 m by 3 m rectangle?", "4 m పొడవు, 3 m వెడల్పు గల దీర్ఘచతురస్రం చుట్టూ ఎంత కంచె కావాలి?",
             ["14 m", "12 m", "7 m"], 0, "Add all four sides. 4 + 3 + 4 + 3 = 14 m.", "నాలుగు భుజాలు కలపాలి. 4 + 3 + 4 + 3 = 14 m."),
        item("Which plot needs less fencing for 8 m²?", "8 m² వైశాల్యానికి ఏ తోటకు తక్కువ కంచె అవసరం?",
             ["8 m × 1 m", ("Both need the same", "రెండింటికీ సమానమే"), "4 m × 2 m"], 2,
             "The two perimeters are 18 m and 12 m. Choose 12 m.", "చుట్టుకొలతలు 18 m, 12 m. కాబట్టి 12 m కంచె సరిపోతుంది."),
    ],
    "practice": [
        item("A bed has 3 rows of 6 one-square-metre tiles. What is its area?", "ఒక్కొక్కటి 1 m² గల 6 గడుల చొప్పున 3 వరుసలు ఉన్నాయి. వైశాల్యం ఎంత?",
             ["9 m²", "12 m²", "18 m²"], 2, "3 × 6 counts all 18 tiles.", "మొత్తం గడుల సంఖ్య 3 × 6 = 18."),
        item("How much rope goes once around a 5 m by 4 m bed?", "5 m పొడవు, 4 m వెడల్పు గల మడి చుట్టూ ఒకసారి తాడు చుట్టాలంటే ఎన్ని మీటర్లు కావాలి?",
             ["9 m", "18 m", "20 m"], 1, "Double the sum of one length and one width. 2 × (5 + 4) = 18 m.", "పొడవు, వెడల్పుల మొత్తాన్ని రెట్టింపు చేస్తే 2 × (5 + 4) = 18 m."),
        item("Which plot covers more land with 16 m of fencing?", "16 m కంచెతో ఏ తోట ఎక్కువ స్థలాన్ని కప్పుతుంది?",
             ["4 m × 4 m", "6 m × 2 m", ("Equal area", "సమాన వైశాల్యం")], 0,
             "Both perimeters are 16 m. The areas are 16 m² and 12 m².", "రెండు చుట్టుకొలతలు 16 m. వైశాల్యాలు 16 m², 12 m²."),
    ],
    "post": [
        item("How much ground does a 7 m by 3 m seed bed cover?", "7 m పొడవు, 3 m వెడల్పు గల నారుమడి వైశాల్యం ఎంత?",
             ["21 m²", "10 m²", "20 m²"], 0, "Seven squares in each of three rows give 7 × 3 = 21 m².", "మూడు వరుసల్లో ఏడు గడుల చొప్పున 7 × 3 = 21 m²."),
        item("What length of border goes around a 6 m by 4 m field?", "6 m పొడవు, 4 m వెడల్పు గల పొలం చుట్టుకొలత ఎంత?",
             ["24 m", "10 m", "20 m"], 2, "The two long edges total 12 m and the two short edges total 8 m.", "రెండు పొడవుల మొత్తం 12 m, రెండు వెడల్పుల మొత్తం 8 m. కలిపితే 20 m."),
        item("Which 18 m² plot needs less fencing?", "18 m² వైశాల్యం గల ఏ తోటకు తక్కువ కంచె కావాలి?",
             ["9 m × 2 m", "6 m × 3 m", ("Equal fencing", "సమాన కంచె")], 1,
             "Compare 2 × (9 + 2) = 22 m with 2 × (6 + 3) = 18 m.", "2 × (9 + 2) = 22 m కంటే 2 × (6 + 3) = 18 m తక్కువ."),
    ],
}

SHADOWS = {
    "subject": ("Science", "విజ్ఞాన శాస్త్రం"),
    "title": ("A moving shadow", "కదిలే నీడ"),
    "goal": ("Predict how a shadow changes when a card moves between a small light and a wall.",
             "చిన్న దీపానికి, గోడకు మధ్య అట్టను కదిపితే నీడ ఎలా మారుతుందో ఊహించండి."),
    "skills": [("Light path", "కాంతి మార్గం"), ("Shadow size", "నీడ పరిమాణం"), ("Fair test", "నిష్పక్షపాత పరీక్ష")],
    "ideas": [
        ("Light travels in straight lines through still, uniform air. An opaque card blocks some rays. A darker region appears behind the card.",
         "ఒకే విధంగా ఉన్న గాలిలో కాంతి సరళ రేఖల్లో ప్రయాణిస్తుంది. కాంతిని అడ్డుకునే అట్ట వెనుక చీకటి భాగం ఏర్పడుతుంది."),
        ("Keep the light and wall fixed. Move the card towards the light. It blocks a wider spread of rays, making a larger shadow on the wall.",
         "దీపం, గోడ స్థానాలను మార్చకుండా అట్టను దీపం వైపు జరపండి. ఎక్కువ కోణంలో కిరణాలు ఆగి గోడపై పెద్ద నీడ ఏర్పడుతుంది."),
        ("Change only the card’s distance from the light. Keep the same card upright and the wall fixed. Record the shadow height at each position.",
         "దీపానికి అట్టకు మధ్య దూరాన్ని మాత్రమే మార్చండి. అదే అట్టను నిటారుగా ఉంచండి. గోడ స్థానాన్ని మార్చకండి. ప్రతిసారీ నీడ ఎత్తు రాయండి."),
    ],
    "experiment": ("Predict first. What happens if the card moves from 60 cm to 30 cm from the light?",
                   "ముందు ఊహించండి. దీపం నుంచి అట్ట దూరం 60 cm నుంచి 30 cmకి తగ్గితే ఏమవుతుంది?"),
    "paper": ("Draw a point light, an upright card and a wall. Draw straight lines from the light through each end of the card to the wall. Move the card and repeat.",
              "ఒక బిందు కాంతి జనకం, నిటారుగా ఉన్న అట్ట, గోడ గీయండి. కాంతి బిందువు నుంచి అట్ట రెండు చివరల మీదుగా గోడ వరకు రేఖలు గీయండి. అట్టను జరిపి మళ్లీ గీయండి."),
    "pre": [
        item("Which object blocks most light?", "ఏ వస్తువు ఎక్కువ కాంతిని అడ్డుకుంటుంది?",
             [("Clear glass", "స్పష్టమైన గాజు"), ("Clear water", "స్వచ్ఛమైన నీరు"), ("Thick cardboard", "మందమైన అట్ట")], 2,
             "Thick cardboard is opaque. It blocks visible light.", "మందమైన అట్ట గుండా కాంతి వెళ్లదు."),
        item("Move the card closer to a small light. The wall stays fixed. What happens to the shadow?",
             "గోడ స్థానాన్ని మార్చకుండా అట్టను చిన్న దీపానికి దగ్గరగా జరిపితే నీడ ఏమవుతుంది?",
             [("It grows", "పెరుగుతుంది"), ("It shrinks", "తగ్గుతుంది"), ("It stays the same", "మారదు")], 0,
             "Near the light the card blocks a wider spread of rays.", "దీపానికి దగ్గరగా అట్ట ఎక్కువ కోణంలో కిరణాలను అడ్డుకుంటుంది."),
        item("To test card distance, which should stay fixed?", "అట్ట దూరం ప్రభావాన్ని పరీక్షించేటప్పుడు దేన్ని స్థిరంగా ఉంచాలి?",
             [("Shadow height", "నీడ ఎత్తు"), ("Light and wall", "దీపం, గోడ"), ("Card position", "అట్ట స్థానం")], 1,
             "Only the card moves. Shadow height is the result to measure.", "అట్టను మాత్రమే జరపాలి. కొలవాల్సిన ఫలితం నీడ ఎత్తు."),
    ],
    "practice": [
        item("Why does an opaque card cast a shadow?", "మందమైన అట్ట వల్ల నీడ ఎందుకు ఏర్పడుతుంది?",
             [("It creates light", "కాంతిని తయారు చేస్తుంది"), ("It blocks rays", "కిరణాలను అడ్డుకుంటుంది"), ("It heats the wall", "గోడను వేడి చేస్తుంది")], 1,
             "Fewer rays reach the wall behind the card.", "అట్ట వెనుక గోడపైకి తక్కువ కాంతి చేరుతుంది."),
        item("At which distance from the light does the same upright card make the largest shadow on a fixed wall?",
             "స్థిరంగా ఉన్న గోడపై అతి పెద్ద నీడ కోసం అట్టను దీపం నుంచి ఎంత దూరంలో ఉంచాలి?",
             ["90 cm", "60 cm", "30 cm"], 2,
             "30 cm is closest to the light. The shadow spreads out most.", "30 cm దూరంలో అట్ట దీపానికి అత్యంత దగ్గరగా ఉండి పెద్ద నీడ ఏర్పడుతుంది."),
        item("Which design tests only the effect of distance?", "దూరం ప్రభావాన్ని మాత్రమే ఏ పద్ధతిలో పరీక్షించవచ్చు?",
             [("Move one card", "ఒకే అట్టను జరపడం"), ("Change card and distance", "అట్టను, దూరాన్ని మార్చడం"), ("Move the light and wall", "దీపాన్ని, గోడను జరపడం")], 0,
             "One change at a time makes the comparison easier to interpret.", "ఒకసారి ఒక మార్పు మాత్రమే చేస్తే ఫలితం అర్థం చేసుకోవడం సులభం."),
    ],
    "post": [
        item("A light shines towards an opaque book. Where does the shadow fall?", "కాంతిని అడ్డుకునే పుస్తకంపై దీపం వెలుగు పడుతోంది. నీడ ఎక్కడ ఏర్పడుతుంది?",
             [("On the bulb", "బల్బుపై"), ("Behind the book, away from the light", "దీపానికి అవతల పుస్తకం వెనుక"), ("Between bulb and book", "బల్బుకు, పుస్తకానికి మధ్య")], 1,
             "The book blocks rays travelling beyond it.", "పుస్తకం అవతలికి వెళ్లే కాంతి కిరణాలను అడ్డుకుంటుంది."),
        item("Move a card towards the fixed wall and away from the point light. What happens to its shadow?",
             "అట్టను దీపానికి దూరంగా గోడ వైపుకు జరిపితే గోడపై నీడ ఏమవుతుంది?",
             [("It disappears", "మాయమవుతుంది"), ("It grows", "పెరుగుతుంది"), ("It shrinks", "తగ్గుతుంది")], 2,
             "At a greater distance from the light the card intercepts a narrower spread of rays.", "దీపానికి దూరంగా అట్ట తక్కువ కోణంలో కిరణాలను అడ్డుకుంటుంది."),
        item("Two trials use different card sizes and positions. Can a difference in shadow height be attributed to position alone?",
             "రెండు పరీక్షల్లో అట్ట పరిమాణం, స్థానం రెండూ మార్చారు. నీడ ఎత్తులో తేడాకు స్థానం ఒక్కటే కారణమని చెప్పగలమా?",
             [("No, size also changed", "లేదు, పరిమాణం కూడా మారింది"), ("Yes, always", "అవును, ఎప్పుడూ"), ("Only for a white wall", "తెల్ల గోడకు మాత్రమే")], 0,
             "Keep card size constant and repeat the comparison.", "అట్ట పరిమాణాన్ని మార్చకుండా మళ్లీ పోల్చండి."),
    ],
}

LESSONS = {"garden": GARDEN, "shadows": SHADOWS}


def worksheet(module, lang):
    """UTF-8 text works on paper or offline without fonts, scripts or remote assets in the file."""
    unit = LESSONS[module]
    headings = (("Before", "ముందు"), ("Practice", "సాధన"), ("After", "తర్వాత"))
    answers = ["Answer key" if not lang else "సమాధానాలు"]
    lines = [unit["title"][lang], unit["goal"][lang]]
    for stage, heading in zip(("pre", "practice", "post"), headings):
        if stage == "practice":
            lines.extend([*map(lambda x: x[lang], unit["ideas"]), unit["experiment"][lang], unit["paper"][lang]])
        lines.append(heading[lang])
        answers.append(heading[lang])
        for n, q in enumerate(unit[stage], 1):
            lines.append(f"{n}. {q.prompt[lang]}\n" + "    ".join(f"{ch}) {opt[lang]}" for ch, opt in zip("ABC", q.options)))
            answers.append(f"{n}. {'ABC'[q.answer]} · {q.why[lang]}")
    return "\n\n".join([*lines, "\f", *answers, "Fieldbook · Sravani Veerapareddy · AI-assisted educational prototype"])
