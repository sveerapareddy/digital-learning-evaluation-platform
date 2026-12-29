"""Original vector drawings. Render locally and pair every graphic with text."""

from base64 import b64encode
from html import escape


def image(body, label, width=500, height=222):
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}">{body}</svg>'
    encoded = b64encode(svg.encode()).decode()
    return f'<img alt="{escape(label, quote=True)}" src="data:image/svg+xml;base64,{encoded}">'


def cover(module):
    # Decorative cover. The topic and learning objective are printed beside it.
    if module == "shadows":
        drawing = """
            <path d="M94 113 433 28V198Z" fill="#FFD77C"/>
            <path d="M238 77 433 28V198L238 149Z" fill="#245566"/>
            <path d="M238 77 433 28M238 149 433 198" stroke="#FFA563" stroke-width="3" stroke-dasharray="7 6"/>
            <rect x="230" y="77" width="16" height="72" rx="4" fill="#F6804C"/>
            <rect x="433" y="10" width="9" height="205" rx="3" fill="#FFFAE7"/>
            <path d="M56 100H94V126H56Z" fill="#FC9665"/>
            <circle cx="94" cy="113" r="14" fill="#FFFAE7"/>
            <path d="M172 184h32m-16-16v32M55 46h18m-9-9v18M326 24h12m-6-6v12" stroke="#9AD9C7" stroke-width="3"/>
        """
    else:
        drawing = """
            <circle cx="364" cy="71" r="46" fill="#F9BC54"/>
            <path fill="#286171" d="M0 119Q68 44 162 82T328 89T500 79V222H0Z"/>
            <path fill="#38877B" d="M0 103Q145 157 248 113T500 110V222H0Z"/>
            <path fill="#235053" d="M0 146Q115 115 245 153T500 131V222H0Z"/>
            <path d="M83 74V61H174M368 198h86v-20" stroke="#FAE2BB" stroke-width="2" fill="none"/>
            <path d="M45 190 125 86H386L466 190V200H45Z" fill="#B34F2C"/>
            <path d="M45 190 125 86H386L466 190Z" fill="#F9AC6C"/>
            <path d="M66 182 132 95H380L445 182Z" fill="#793E33"/>
            <path stroke="#FFCE93" stroke-width="2" d="M98 138H413M194 94 161 183M255 94V183M317 94 350 183"/>
            <path d="M109 35q11-4 18 6q2-11 14-12m37 17q7-2 11 5q3-7 10-8" stroke="#FAE2BB" fill="none" stroke-width="3"/>
        """
        for i, (x, y) in enumerate(((151, 124), (218, 124), (290, 124), (359, 124),
                                     (119, 171), (209, 171), (303, 171), (393, 171))):
            color = ("#63C89A", "#A3DE8D")[i % 2]
            drawing += f"""
                <g transform="translate({x} {y})">
                <ellipse cy="2" rx="21" ry="5" fill="#542D2E"/>
                <path d="M0 0Q-22 0-22-21Q-4-23 0 0M0 0Q-2-32 23-28Q25-4 0 0" fill="{color}"/>
                <path d="M0 2Q-15-20 0-35Q18-17 0 2" fill="#2EA282"/>
                </g>"""
    return image(drawing, "")


def plot(length, width, label):
    step = min(390 / length, 155 / width)
    x, y = 265 - length * step / 2, 127 - width * step / 2
    cells = ""
    for i in range(length):
        for j in range(width):
            shade = "#ACDEC7" if (i + j) % 2 else "#68BEA4"
            cells += f'<rect x="{x+i*step}" y="{y+j*step}" width="{step}" height="{step}" fill="{shade}" stroke="white"/>'
    return image(f"""
        <g style="font: bold 19px sans-serif" text-anchor="middle" fill="#152C40">
        <text x="265" y="{y-15}">{length} m</text>
        <text x="{x-32}" y="133">{width} m</text></g>
        {cells}
        <rect x="{x}" y="{y}" width="{length*step}" height="{width*step}"
            fill="none" stroke="#AE441B" stroke-width="4"/>""", label)


def rays(distance, label):
    # Uniform scale of 3 SVG units per cm. The card spans 10 cm.
    card = 55 + 3 * distance
    reach = 15 * 120 / distance
    return image(f"""
        <path d="M55 95 415 {95-reach}V{95+reach}Z" fill="#EDAE53" opacity=".6"/>
        <path d="M{card} 80 415 {95-reach}V{95+reach}L{card} 110Z" fill="#476475"/>
        <path d="M55 95 415 {95-reach}M55 95 415 {95+reach}" stroke="#AE441B" stroke-width="2" stroke-dasharray="4 4"/>
        <path stroke="#152C40" stroke-width="5" d="M415 8V182"/>
        <path stroke="#AE441B" stroke-width="7" d="M{card} 80V110"/>
        <circle cx="55" cy="95" r="8" fill="#AE441B"/>
        <g style="font: bold 18px sans-serif" fill="#152C40" text-anchor="middle">
        <text x="{card}" y="45">10 cm</text>
        <text x="{(55+card)/2}" y="172">{distance} cm</text>
        <path d="M55 141v9h{distance*3}v-9M55 185v8h360v-8" fill="none" stroke="#08786B" stroke-width="2"/>
        <text x="235" y="215">120 cm</text></g>""", label)
