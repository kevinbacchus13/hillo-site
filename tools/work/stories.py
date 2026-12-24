"""One story section per case, built from that business's own world (its device, colours and type).
This is what keeps the case pages from being one template: each trade tells its moment differently.
All numbers and names are fictional examples from the concept demos."""


def fernlow(c, chat):
    return f"""
<section class="st st-fernlow" aria-labelledby="st-h">
  <div class="wrap grid in">
    <figure class="arch"><img src="/work/img/fernlow/arch.webp" width="1024" height="1280" alt="A bath by an arched window, looking over the misty Wilderness lagoon" loading="lazy" decoding="async"></figure>
    <div class="body">
      <span class="label">The sum, for one stay</span>
      <h2 id="st-h" class="disp">One stay, two ways.</h2>
      <div class="bill">
        <div><h3>Through a booking site</h3><dl><dt>3 nights at R4&nbsp;000</dt><dd>R12&nbsp;000</dd><dt>Commission, about 15%</dt><dd>−R1&nbsp;800</dd><dt>The house keeps</dt><dd>R10&nbsp;200</dd></dl></div>
        <div class="on"><h3>Booked direct with Tess</h3><dl><dt>3 nights at R4&nbsp;000</dt><dd>R12&nbsp;000</dd><dt>Commission</dt><dd>R0</dd><dt>The house keeps</dt><dd>R12&nbsp;000</dd></dl></div>
      </div>
      <p class="sum"><b>R1&nbsp;800</b> more for the house, on one stay.</p>
      <small>An example, not a promise. Booking sites charge about 15% on average.</small>
    </div>
  </div>
</section>"""


def milkwood(c, chat):
    steps = [("21:40", "Saturday", "A cracked tooth. Ada answers, says it’s automated, and that Dr Olivier is on call."),
             ("21:41", "", "Her four warning-sign questions. None of them, so her written advice for a cracked tooth."),
             ("21:42", "", "Booked for Monday. Dr Olivier gets the message tonight."),
             ("07:30", "Monday", "Seen first thing, in the slot she keeps free for emergencies.")]
    li = "".join(f'<li><time class="disp">{t}</time><span><b>{d}</b> {x}</span></li>' if d else f'<li><time class="disp">{t}</time><span>{x}</span></li>' for t, d, x in steps)
    return f"""
<section class="st st-milkwood" aria-labelledby="st-h">
  <div class="wrap grid in">
    <div class="body">
      <span class="label">After hours, minute by minute</span>
      <h2 id="st-h" class="disp">Saturday, 21:40.</h2>
      <ol class="night">{li}</ol>
      <p class="flag">With any warning sign, Ada books nothing. It sends the patient to emergency care, 10177 or 112, and tells the dentist.</p>
    </div>
    <div class="chatcol">{chat}<p class="note">Example conversation. Ada is an automated assistant, and says so.</p></div>
    <p class="sum">One emergency booked on a Saturday night is a patient who didn’t go somewhere else on Monday. <small>An example, not a promise.</small></p>
  </div>
</section>"""


def outeniqua(c, chat):
    cards = [
        ("tap", "0412", "Booked", "", "11:04", "Dripping kitchen tap", [("Customer", "Marlene"), ("Where", "Herold’s Bay"), ("Wanted", "Thu 14 Jan, 10:30")], "Sent in Afrikaans. Kit answered in Afrikaans."),
        ("burst", "0413", "Urgent", " red", "11:38", "Burst pipe under the sink", [("Customer", "Nomvula"), ("Where", "Pacaltsdorp"), ("Wanted", "Today, 13:00")], "Water off by 11:40. Riaan phoned back at 11:43."),
        ("coc", "0414", "Passed to Riaan", "", "12:20", "COC for a house sale", [("Customer", "Annelize"), ("Where", "Wilderness"), ("Wanted", "A quote")], "Kit doesn’t quote, so it handed the job to Riaan."),
    ]
    out = []
    for img, no, stamp, red, t, job, fields, note in cards:
        f = "".join(f"<dt>{a}</dt><dd>{b}</dd>" for a, b in fields)
        out.append(f'<li class="card"><img src="/work/img/outeniqua/{img}.webp" width="960" height="1200" alt="" loading="lazy" decoding="async"><div class="tx"><p class="top"><span class="no">No. {no}</span><span class="stamp{red}">{stamp}</span></p><p class="job disp"><time>{t}</time> {job}</p><dl>{f}</dl><p class="nt">{note}</p></div></li>')
    return f"""
<section class="st st-outeniqua" aria-labelledby="st-h">
  <div class="wrap in">
    <div class="grid hd">
      <p class="big disp" aria-hidden="true">3</p>
      <div><span class="label">Tuesday, 11:00 to 13:00</span><h2 id="st-h" class="disp">Riaan was in a roof. Three WhatsApps came in.</h2><p>Kit turned each one into the job card he works from.</p></div>
    </div>
    <ol class="cards">{''.join(out)}</ol>
  </div>
</section>"""


def maren(c, chat):
    ticks = "".join(f'<li{" class=\"on\"" if w in (0, 14) else ""}><span>{w}</span></li>' for w in range(15))
    return f"""
<section class="st st-maren" aria-labelledby="st-h">
  <div class="wrap in">
    <div class="grid hd">
      <span class="label">The second visit</span>
      <h2 id="st-h" class="disp">Fourteen weeks, one reply.</h2>
    </div>
    <div class="weeks" aria-hidden="true"><ol>{ticks}</ol><span class="w">weeks</span></div>
    <ol class="marks">
      <li><b>Week 0, 22:04</b><span>The night of a treatment: “Can I go to gym tomorrow?” Noa answers from Dr Maren’s own aftercare notes.</span></li>
      <li><b>Week 14, 09:00</b><span>Noa writes first: a good time for a top-up, with two of Dr Maren’s times, and STOP.</span></li>
      <li><b>Week 14, 09:12</b><span>“Saturday please.” Booked, with a reminder on Friday.</span></li>
    </ol>
    <div class="grid pair">
      <figure class="ph"><img src="/work/img/maren/writing.webp" width="960" height="1280" alt="A doctor writing notes at a desk" loading="lazy" decoding="async"></figure>
      <div class="chatcol">{chat}<p class="note">Example conversation. Noa is an automated assistant, and says so.</p></div>
    </div>
    <p class="sum"><span class="disp">1</span> reply, from Noa’s message to a booked top-up. <small>An example, not a promise.</small></p>
  </div>
</section>"""


def slack(c, chat):
    hours = "".join(f"<span>{h:02d}<i>:00</i></span>" for h in range(8, 15))
    rows = [("18:10", "Cancelled", "cut", "Lauren · balayage"),
            ("18:11", "Released", "open", "Open"),
            ("18:12", "Offered", "offer", "Waiting list"),
            ("18:21", "Taken", "taken", "Nomsa · R1&nbsp;850")]
    r = "".join(f'<li><time>{t}</time><span class="st-l">{l}</span><span class="track"><span class="bar {k}">{x}</span></span></li>' for t, l, k, x in rows)
    return f"""
<section class="st st-slack" aria-labelledby="st-h">
  <div class="wrap in">
    <div class="grid hd">
      <span class="label">Ilse’s book, Friday evening</span>
      <h2 id="st-h" class="disp">Saturday, 09:00 to 13:00.</h2>
    </div>
    <div class="ruler"><div class="hrs" aria-hidden="true"><span></span><span></span>{hours}</div><ol>{r}</ol></div>
    <p class="sum"><span class="disp">11 minutes</span> from cancelled to taken. <small>An example, not a promise.</small></p>
    <div class="grid pair">
      <div class="chatcol">{chat}<p class="note">Example conversation. Bea is an automated assistant, and says so.</p></div>
      <div class="side">
        <figure class="ph"><img src="/work/img/slack-water/hands.webp" width="960" height="1200" alt="A colourist painting balayage onto long hair" loading="lazy" decoding="async"></figure>
        <p>Only clients with a current skin test are offered a colour slot, which is why a same-evening fill is safe. Lauren’s deposit moves to her next booking.</p>
        <p class="dev"><b>In development.</b> {c['dev']}</p>
      </div>
    </div>
  </div>
</section>"""


def kob(c, chat):
    rows = [("18:30", "Inside", "4", "Pieter", ""),
            ("19:00", "Inside", "2", "Lindiwe", ""),
            ("19:30", "Deck", "3", "Sam", ""),
            ("20:15", "Deck", "<s>6</s> 4", "Naledi", "Gluten-free · booked by Ivy, Fri 19:26 · checked Sat 10:00"),
            ("20:30", "Inside", "2", "Johan", "")]
    tr = "".join(f'<tr{" class=\"on\"" if n else ""}><td>{t}</td><td>{w}</td><td>{p}</td><td>{nm}{"<small>" + n + "</small>" if n else ""}</td></tr>' for t, w, p, nm, n in rows)
    return f"""
<section class="st st-kob" aria-labelledby="st-h">
  <div class="wrap grid in">
    <figure class="ph"><img src="/work/img/kob-and-coal/grill.webp" width="1100" height="825" alt="Fish on a wood-fire grill, plates lined up behind" loading="lazy" decoding="async"><figcaption>Friday, 19:24. Thandi is at the coals.</figcaption></figure>
    <div class="body">
      <span class="label">The book for Saturday</span>
      <h2 id="st-h" class="disp">Nobody put the tongs down.</h2>
      <div class="sheet"><table><caption>Saturday 12 December · Dinner</caption><thead><tr><th>Time</th><th>Where</th><th>People</th><th>Name</th></tr></thead><tbody>{tr}</tbody></table></div>
      <p class="sum"><span class="disp">2 minutes</span> from “table for 6?” to booked, mid-service. <small>An example, not a promise.</small></p>
    </div>
  </div>
</section>"""


def kiara(c, chat):
    days = [("Sun", "21:14", "A sore knee after a trail race. Lia offers three times.", ""),
            ("Mon", "", "Reminder from Lia.", ""),
            ("Tue", "06:45", "Running injury assessment with Kiara, before work.", " on"),
            ("Wed", "", "", ""), ("Thu", "", "", ""), ("Fri", "", "", ""), ("Sat", "", "", "")]
    li = "".join(f'<li class="d{o}"><b>{d}</b>' + (f'<time class="disp">{t}</time>' if t else "") + (f"<span>{x}</span>" if x else "") + "</li>" for d, t, x, o in days)
    return f"""
<section class="st st-kiara" aria-labelledby="st-h">
  <div class="wrap grid in">
    <div class="body">
      <span class="label">A runner’s week</span>
      <h2 id="st-h" class="disp">Booked Sunday night. Seen Tuesday at&nbsp;06:45.</h2>
      <ol class="week">{li}</ol>
      <p class="sum"><span class="disp">3</span> messages to book a first visit, while Kiara was off. <small>An example, not a promise.</small></p>
    </div>
    <figure class="ph"><img src="/work/img/kiara/gait.webp" width="1400" height="933" alt="A runner filmed on a treadmill for a gait analysis" loading="lazy" decoding="async"></figure>
  </div>
</section>"""


STORIES = {"fernlow": fernlow, "milkwood": milkwood, "outeniqua": outeniqua, "maren": maren,
           "slack-water": slack, "kob-and-coal": kob, "kiara": kiara}
