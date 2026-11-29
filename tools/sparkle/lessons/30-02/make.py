#!/usr/bin/env python3
"""Writes data.json and fixes.json for 30.02 (run from this folder). Case 30 part 2 "The Ribbon Judge" (Dr. Priya Nair, Unit 7, Palmetto Springs):
the art show opens with the saved rainbow crayon, but Sunshine Freight claims other entries "became new" too. Which changes truly made a NEW substance?
This is the LAST lesson of the year. SC.4.P.9.1 (evidence of a chemical change).
New (Bethany's brainstorm, 29 Nov 2026): case.notice (art-show judge card), flippair (Warm-Up: two boxes, flip-and-pair match + verdict),
twolane (Part 1: a physical lane and a chemical lane side by side), detector (Part 2: the five-light evidence sensor), judgeshow (Part 4 = the old
Explore: judge five art-show entries, one twist), ribbon (after the solve, the wow: real-photo gallery + award the Amazing Chemistry ribbon).
No tool (day 2). Part C = the Year-End Reflection portfolio (the plan's task). CER on the "all chemical changes are fast" claim. SCRIPTS ONLY: nothing generated."""
import json, copy, os
P = json.load(open('../12-01/data.json', encoding='utf-8'))
O = json.load(open('../30-01/data.json', encoding='utf-8'))
Q = json.load(open('../29-02/data.json', encoding='utf-8'))
H3 = '<h3 style="font-size:22px;color:#0E1C42;font-weight:900;margin-bottom:10px;margin-top:22px;">'
F = []
def fx(kind, why, old, new, regex=False):
    e = {'kind': kind, 'why': why, 'old': old, 'new': new}
    if regex: e['regex'] = True
    F.append(e)

# ---------------------------------------------------------------- labels (standing approval + ticked)
fx('fix', 'unit label: “Ecosystems & Energy” is a leftover; Module 30 sits under Matter, Magnets & Changes', '<div class="info-detail">Ecosystems &amp; Energy</div>', '<div class="info-detail">Matter, Magnets &amp; Changes</div>')
fx('fix', 'science label: chemical change is physical science', '<div class="info-detail">Life Science</div>', '<div class="info-detail">Physical Science</div>')
fx('fix', 'standards label (ticked): drop the Texas TEKS code; the plan lists only SC.4.P.9.1', '<div class="info-value">SC.4.P.9.1 · TEKS 4.6(D)</div>', '<div class="info-value">SC.4.P.9.1</div>')
fx('fix', 'quarter label in the footer: week 30 is Q4 (the header already says Q4)', 'Science &middot; Quarter 3 &middot; Student Lesson Page', 'Science &middot; Quarter 4 &middot; Student Lesson Page')

# ---------------------------------------------------------------- Warm-Up: the toaster/energy-converter block is a 22.01 leftover → the two-boxes hook (flippair)
fx('fix', '22.01 leftover (ticked): the Warm-Up title named the toaster lesson',
   '<div class="act-title">🌅 Warm-Up: What Goes In, What Comes Out?</div>\n        <div class="act-subtitle">A familiar device, a hidden change</div>',
   '<div class="act-title">🌅 Warm-Up: Two Boxes, One Question</div>\n        <div class="act-subtitle">One melted, one changed — but only one is new</div>')
fx('fix', '22.01 leftover (ticked): the toaster → the two art-show boxes',
   '<p>Think about a toaster. You drop in cold bread. A minute later, you pull out hot toast.</p>',
   '<p>The art show opens today. Two boxes came back from that hot truck. One holds yesterday’s rainbow crayon slab. The other holds a wire sculpture that went in shiny silver and came out covered in reddish-brown rust.</p>')
fx('fix', '22.01 leftover (ticked): the toaster sketch → the game (played on the page), and the flippair anchor',
   "<p>In your notebook, draw a quick sketch of a toaster. On one side, label what goes IN. On the other, label what comes OUT. (Hint: bread on both sides — but something invisible is also going in. What is it?)</p>",
   '<p>Both boxes changed in the heat. But only one of them is really a new material. Match each thing to what it became, then decide: same stuff, or something new?</p>')
fx('fix', '22.01 leftover (ticked): Notice & Wonder about the toaster',
   r'<div class="socratic-q">\s*<span class="sq-icon">🤔</span>\s*<div>\s*<div class="label">Notice &amp; Wonder</div>.*?</div>\s*</div>\s*</div>\s*', '', True)
fx('fix', '22.01 leftover (ticked): the “energy can CONVERT … toasters” callout',
   r'<div class="callout callout-tip">\s*<span class="callout-icon">💡</span>\s*<p>Today you\'ll learn that energy can CONVERT.*?</p>\s*</div>\s*', '', True)

# ---------------------------------------------------------------- Word Wall: Device and Magnetic are leftovers → Evidence and Physical change
fx('fix', 'Word Wall (ticked): “Device” is an energy-lesson leftover; this lesson is about evidence of a new substance',
   '<div class="fc-emoji">⚙️</div><div class="fc-word">Device</div><div class="fc-tap">tap to flip</div></div><div class="flip-card-back"><div class="fc-word-back">Device</div><div class="fc-def">A tool or machine designed to do a job. Most devices convert energy from one form to another — a flashlight, a toaster, a fan are all devices.</div>',
   '<div class="fc-emoji">🔎</div><div class="fc-word">Evidence</div><div class="fc-tap">tap to flip</div></div><div class="flip-card-back"><div class="fc-word-back">Evidence</div><div class="fc-def">Observations that help you prove what happened. A color you can’t reverse, a new gas or a new smell are evidence of a chemical change.</div>')
fx('fix', 'Word Wall (ticked): “Magnetic” is a magnet-lesson leftover; this lesson contrasts physical and chemical change',
   '<div class="fc-emoji">🔩</div><div class="fc-word">Magnetic</div><div class="fc-tap">tap to flip</div></div><div class="flip-card-back"><div class="fc-word-back">Magnetic</div><div class="fc-def">A material that a magnet can attract. Iron, nickel, and steel are magnetic. Aluminum, copper, plastic, and wood are not.</div>',
   '<div class="fc-emoji">♻️</div><div class="fc-word">Physical change</div><div class="fc-tap">tap to flip</div></div><div class="flip-card-back"><div class="fc-word-back">Physical change</div><div class="fc-def">A change in shape, size or state, but NOT in the material. Melted wax is still wax. Torn paper is still paper. Nothing new forms.</div>')
fx('plain', 'Word Wall: no dashes in the definitions', 'The starting materials are no longer there — they became something else.', 'The starting materials are gone. They became something else.')
fx('plain', 'Word Wall: no dashes', 'When wood burns, ash and smoke are new substances — the wood is gone.', 'When wood burns, the ash and smoke are new substances and the wood is gone.')
fx('plain', 'Word Wall: no dashes', 'A chemical change where iron + air + water slowly form a NEW reddish-brown substance called rust (iron oxide).', 'A chemical change where iron, air and water slowly form a NEW reddish-brown substance called rust (iron oxide).')
fx('plain', 'cut filler; no dash', r"<p>These six words show up all through the lesson\. <strong>Tap a card to flip it</strong>.*?</p>",
   '<p><strong>Tap a card to flip it</strong> and read what the word means.</p>', True)
fx('fix', 'supply list (ticked): “a sunny window” is a copy-paste leftover', r'\s*<span class="need-chip"><span>🔆</span>A sunny window or memory of one</span>', '', True)
fx('fix', 'supply list (ticked): no notebook needed (answers are typed on the page)', r'\s*<span class="need-chip"><span>📓</span>Science notebook</span>', '', True)

# ---------------------------------------------------------------- Part 1 (two-lane compare)
fx('plain', 'Part 1: no dashes', 'The starting materials are gone — they\'ve transformed into something else with different properties.',
   'The starting materials are gone. They turned into something else with different properties.')
fx('plain', 'Part 1: no dashes; anchor for the two-lane game',
   'When iron <span class="vtip">rusts<span class="vtip-box"><span class="vtip-word">Rusting</span>Iron + air + water → rust.</span></span>, the silver-gray iron is gone — replaced by reddish-brown rust. When wood <span class="vtip">burns<span class="vtip-box"><span class="vtip-word">Burning</span>Fast chemical change with light + heat.</span></span>, the wood becomes ash, gas, water vapor, and light. When pancake batter cooks, the gooey batter becomes a soft, dry pancake.',
   'When iron <span class="vtip">rusts<span class="vtip-box"><span class="vtip-word">Rusting</span>Iron, air and water make rust.</span></span>, the silver-gray iron is gone, replaced by reddish-brown rust. When wood <span class="vtip">burns<span class="vtip-box"><span class="vtip-word">Burning</span>A fast chemical change with light and heat.</span></span>, the wood becomes ash, gas and light. Pancake batter cooks into a soft, dry pancake you can’t turn back.</p>\n      <p>Try it: run a melt and a burn side by side, and watch which one comes back.')
fx('cut', 'lean: the Stop & Think (rusty nail) is played by the two-lane game and the detector, so keep one thinking stop per tab',
   r'<div class="socratic-q">\s*<span class="sq-icon">🛑</span>\s*<div>\s*<div class="label">Stop &amp; Think</div>.*?</div>\s*</div>\s*</div>\s*', '', True)

# ---------------------------------------------------------------- Part 2 (the evidence + detector); cut the duplicate infographic, Key Concept, Stop & Reason
fx('plain', 'Part 2: anchor for the detector game after the “two or three clues” line',
   'One clue alone might not be enough. But if you see TWO or THREE clues together — like burning wood (light + heat + smoke + smell) — you can be confident a chemical change happened.',
   'One clue alone might not be enough. But if you see TWO or THREE clues together, like burning wood (light, heat, smoke and a new smell), you can be sure a chemical change happened.</p>\n      <p>Try it: run the detector over three real changes and count the signs.')
fx('plain', 'Part 2: no dashes in the misconception box (it is the CER claim later, so keep the idea)',
   'Some people think chemical changes always happen fast and dramatically (like fireworks). Many are slow — rust takes weeks or months. The speed isn\'t the test. What matters is whether NEW substances formed.',
   'Some people think chemical changes always happen fast, like fireworks. Many are slow. Rust takes weeks or months. Speed is not the test. What matters is whether a NEW substance formed.')
fx('cut', 'lean: the six-change infographic repeats what the detector and judge games show',
   r'<div class="lesson-figure scroll-reveal">\s*<div class="lesson-figure-label">⚗️ Six Chemical Changes.*?</div>\s*</div>\s*(?=<div style="background:#FFF6E5)', '', True)
fx('cut', 'lean: the Key Concept box repeats the paragraph above it',
   r'<div style="background:#FFF6E5;border:2\.5px solid #F0C97A;[^>]*>\s*<div[^>]*>⭐ Key Concept</div>.*?</p>\s*</div>\s*', '', True)
fx('cut', 'lean + leftover: the Stop & Reason names “the three devices above”, an energy-lesson leftover',
   r'<div class="socratic-q">\s*<span class="sq-icon">🧠</span>\s*<div>\s*<div class="label">Stop &amp; Reason</div>.*?</div>\s*</div>\s*</div>\s*', '', True)

# ---------------------------------------------------------------- the tap diagram → Part 4 = the old Explore (judge the art show)
fx('cut', 'lean: the Four Chemical Changes tap diagram, the Observe & Reason, the two Amazing Florida Facts, the phosphate Florida connection and the 5th-grade Go Deeper all come out. Part 4 = the old Explore: judge the art-show entries',
   H3 + 'Four Chemical Changes</h3>.*?(?=<div class="tab-next-wrap">)',
   H3 + 'Part 3 · Judge the Art Show</h3>\n      <p>The art show is open, and the giant rainbow crayon is the star. But Sunshine Freight is back: “Other entries changed in that hot truck too, so THEY became new materials as well.”</p>\n      <p>The judge needs help. Look at each entry, read what you can observe, and rule on it: new substance, or same stuff in a new shape?</p>\n\n      ', True)
fx('cut', 'Part 4 replaces the Explore tab, so the next button goes to Self-Check',
   '''<div class="tab-next-wrap">
        <button class="tab-next-btn" onclick="switchTab('explore')">Continue to 🔬 Explore →</button>''',
   '''<div class="tab-next-wrap">
        <button class="tab-next-btn" onclick="switchTab('quiz')">Continue to 🧠 Self-Check →</button>''')
fx('cut', 'lean: no Explore tab button', r'\s*<button class="tab-btn" data-tab="explore"[^>]*>.*?</button>', '', True)
fx('cut', 'lean: tab order without Explore', "var TAB_ORDER = ['vocab','lesson','explore','quiz','assignment'];", "var TAB_ORDER = ['vocab','lesson','quiz','assignment'];")
fx('cut', 'lean: remove the whole Explore tab (its Year-End Reflection becomes Part C; its facts and Go Deeper go with it)',
   r'<!-- ═+ -->\s*<!-- TAB 3: GUIDED EXPLORATION\s*-->\s*<!-- ═+ -->\s*<div class="tab-panel" id="tab-explore">.*?(?=<!-- ═+ -->\s*<!-- TAB 4)', '', True)

# ---------------------------------------------------------------- Assignment
fx('cut', 'lean: no Part A word bank', r'<p[^>]*>🔍 Part A &mdash; Match the Word</p>.*?(?=<p[^>]*>🌿 Part B)', '', True)
fx('plain', 'Part B question 5 no longer points at the cut diagram (same task)',
   'Pick ONE chemical change from the diagram (burning wood, iron rusting, baking bread, baking soda + vinegar). Name TWO pieces of evidence and the NEW substance that formed.',
   'Pick ONE chemical change from today: burning wood, iron rusting, baking bread, or baking soda and vinegar. Name TWO pieces of evidence and the NEW substance that formed.')
fx('plain', 'Part B question 5 label (Gathered Answers)', 'data-label="Pick ONE chemical change from the diagram (burning..."', 'data-label="One chemical change: two pieces of evidence and the new substance"')
fx('cut', 'Part B: Bethany kept Q5 and Q7; cut Q6 (physical vs chemical is taught by the two-lane game and the case)',
   r'<div class="pq">\s*<span class="pq-num"[^>]*>6</span>.*?id="ans-2"[^>]*></textarea>\s*', '', True)
fx('plain', 'Part B question 7 label (Gathered Answers)', 'data-label="YEAR-END REFLECTION: Name ONE specific concept fro..."', 'data-label="What surprised you most this year, and why"')
fx('fix', '9.01 leftover (ticked): Part C was a food chain; the plan’s task is the Year-End Reflection portfolio',
   '🎨 Part C &mdash; Build Your Own Food Chain', '🎨 Part C &mdash; Your Year-End Scientist Portfolio')
fx('fix', '9.01 leftover (ticked): Part C task → the year-end portfolio (typed on the page, plus a required labeled drawing)',
   r'<p style="font-size:15px;color:#9A8E82;margin-bottom:14px;">In your science notebook, draw a <strong>new</strong> food chain.*?<p style="font-size:15px;color:#9A8E82;margin-bottom:14px;">Use colors\. Label every part\.</p>',
   '<p style="font-size:15px;color:#9A8E82;margin-bottom:14px;">Close out your year like a real scientist. Fill in your portfolio below: your <strong>favorite science topic</strong> this year, <strong>three things</strong> you learned, and <strong>one question</strong> you still want to explore in 5th grade.</p>\n      <p style="font-size:15px;color:#9A8E82;margin-bottom:14px;">Then draw and label your favorite science moment from the year.</p>', True)
fx('fix', '9.01 leftover (ticked): Reflect asked about a hawk; the lean shape cuts Reflect',
   r'<div class="socratic-q">\s*<span class="sq-icon">🤔</span>\s*<div>\s*<div class="label">Reflect</div>.*?</div>\s*</div>\s*</div>\s*', '', True)
fx('plain', 'shorter CER directions (the C/E/R boxes explain each part)',
   "Write a short argument explaining whether you agree or disagree. Use at least <strong>two pieces of evidence</strong> from today's lesson to support your claim.",
   'Do you agree or disagree? Prove it with <strong>two pieces of evidence</strong> from today’s lesson.')
fx('plain', 'shorter', 'All of your written responses — gathered in one place so you can copy or download them for Canvas turn-in.', 'All your answers in one place. Copy or download them to turn in on Canvas.')
fx('cut', 'lean: checklist without Part A', r'<div class="checklist-item"[^>]*>\s*<span class="check-icon"[^>]*>☐</span>\s*<span[^>]*><strong>Part A:</strong>.*?</div>\s*', '', True)
fx('plain', 'checklist: Part B has 2 questions now', 'Questions 5, 6, and 7 answered in complete sentences using lesson vocabulary.', 'Both questions answered in complete sentences, using words from today.')
fx('plain', 'checklist: Part C matches the portfolio task and ends with the required sketch',
   'A year-end Scientist Portfolio with a favorite topic, 3 things learned, a question for 5th grade, a Florida connection, and a closing thought.',
   'My portfolio: a favorite topic, 3 things I learned and a question for 5th grade. Plus your labeled sketch.')
fx('cut', 'lean: no separate Big Question answer', r'<div class="checklist-item"[^>]*>\s*<span class="check-icon"[^>]*>☐</span>\s*<span[^>]*><strong>Key Question Response:</strong>.*?</div>\s*', '', True)
fx('cut', 'lean: no separate Big Question answer', r"<p>Now that you've finished the lesson, write a <strong>2–3 sentence answer</strong>.*?</p>\s*", '', True)
fx('plain', 'checklist: shorter evidence line',
   '<strong>Evidence Response:</strong> I made a claim about whether all chemical changes happen fast, supported with two pieces of evidence.',
   '<strong>Use Your Evidence:</strong> My claim about whether all chemical changes are fast, with two pieces of evidence.')
fx('cut', 'lean: answers are typed on the page, so one way to turn in (this also drops “explaining your food chain”, a 9.01 leftover)',
   r'Submit your work however works best for you:<br/><br/>.*?(?=\s*</div>\s*</div>)',
   'Download your field journal (it has your answers and your sketch) and upload it to the Canvas assignment. Or copy your Gathered Answers (above) into Canvas.', True)

fx('fix', 'add a checklist line for the year-end presentation (the slide studio)',
   '<div style="background:#FFF7EE;border:2px solid #F0DCC4;border-radius:14px;padding:14px 18px;">\n            <div style="font-size:13px;color:#C7922C;text-transform:uppercase;letter-spacing:0.5px;font-weight:800;margin-bottom:8px;">📎 How to Submit</div>',
   '<div class="checklist-item" onclick="this.classList.toggle(\'checked\')" style="display:flex;align-items:flex-start;gap:10px;padding:10px 14px;background:#FAFAF6;border:1.5px solid #E8DDD2;border-radius:12px;margin-bottom:16px;cursor:pointer;transition:background .2s,border-color .2s;user-select:none;">\n            <span class="check-icon" style="font-size:20px;flex-shrink:0;width:28px;height:28px;display:flex;align-items:center;justify-content:center;border-radius:8px;border:2px solid #D0C8BE;background:#fff;transition:all .2s;">☐</span>\n            <span style="font-size:16px;color:#2B1D12;line-height:1.55;"><strong>Presentation:</strong> I built my 6 slides, added my voice, and downloaded my presentation to turn in.</span>\n          </div>\n\n          <div style="background:#FFF7EE;border:2px solid #F0DCC4;border-radius:14px;padding:14px 18px;">\n            <div style="font-size:13px;color:#C7922C;text-transform:uppercase;letter-spacing:0.5px;font-weight:800;margin-bottom:8px;">📎 How to Submit</div>')

# ---------------------------------------------------------------- the story / DATA
PRIYA = O['crew']['priya']
CRED_DET = 'Campfire: Jon Sullivan, public domain · Baking soda and vinegar: katerha, CC BY 2.0 · both via Wikimedia Commons'
CRED_RIB = ('Rust: C Avery, CC BY 3.0 · Burnt wood fragments: National Museums Liverpool, CC BY-SA 4.0 · '
            'Toasted bread: public domain · Moldy oranges: Downtowngal, public domain · all via Wikimedia Commons')
CRED_JS = 'Rust: C Avery, CC BY 3.0 · Baking soda and vinegar: katerha, CC BY 2.0 · both via Wikimedia Commons'
D = {
    'lesson': '30.02', 'week': 30, 'day': 2, 'guide': 'priya', 'prefix': 'g4sci-30-2', 'manifestKey': '30-02',
    'paths': P['paths'], 'crew': {'priya': PRIYA},
    'expedition': {'num': 30, 'title': 'The Melted Box'},
    'ambient': {'icon': '🎨', 'label': 'Art show day'},
    'case': {
        'num': 30, 'title': 'The Ribbon Judge', 'style': 'hall',
        'hook': 'Dr. Priya Nair again. Yesterday we saved the art show: the melted crayons were only a physical change, and we poured them into one giant rainbow crayon. But Sunshine Freight is not done. “Fine,” they said, “the crayons were okay. But LOOK at these other entries. THEY became new materials in that hot truck.” The judge has one Amazing Chemistry ribbon to give. Which entry truly made a new substance?',
        'notice': {
            'head': 'PALMETTO SPRINGS · END-OF-YEAR ART SHOW',
            'title': 'Judge’s Card · Case 30, Part 2',
            'rows': [['Star piece', 'The giant rainbow crayon (saved!)'],
                     ['The question', 'Sunshine Freight says other entries “became new” too'],
                     ['The prize', 'One Amazing Chemistry ribbon'],
                     ['Your job', 'Find which changes truly made a NEW substance']],
            'line': 'A new substance means a chemical change. A new shape is only physical.'},
        'stills': [],
        'question': 'Which art-show changes truly made a new substance?',
        'how': 'Find 4 clues as you work through the lesson. Then crack the case (solve it) at the top of the Assignment tab.',
        'clues': [
            {'id': 'flippair', 'icon': '🔗', 'where': 'Warm-Up: the two boxes', 't': 'The crayon melted and came right back. The shiny wire turned to rust and did NOT. A change you can reverse keeps the same material. Rust is a brand-new one.'},
            {'id': 'twolane', 'icon': '🔥', 'where': 'The Lesson, Part 1: the two lanes', 't': 'Melting wax cools right back to wax. Burning wax leaves soot and smoke that never go back. Only the burn made something new.'},
            {'id': 'detector', 'icon': '🔦', 'where': 'The Lesson, Part 2: the evidence detector', 't': 'Color you cannot reverse, a new gas, smoke or light, heat, a new smell. Two or more of these signs mean a new substance formed.'},
            {'id': 'judgeshow', 'icon': '🎨', 'where': 'The Lesson, Part 3: judge the art show', 't': 'Rust, toasting and fizzing each made a new material. The melted crayon and the torn paper are just new shapes.'},
        ],
        'solve': {
            'title': 'Award the evidence', 'q': 'Which entries truly made a NEW substance?',
            'options': [
                {'t': 'The rusted wire, the toasted-marshmallow diorama, and the baking-soda fizz sculpture. Each one shows evidence of a new substance. The rainbow crayon and the torn-paper collage are just new shapes.', 'right': True,
                 'why': 'Case cracked! Rust, a toasted new smell, and a new gas are all evidence of a chemical change. Melting and tearing only change the shape.'},
                {'t': 'All five entries, because every one of them looks different now.', 'why': 'How it looks is not the test. The crayon and the torn paper changed shape but stayed the same material.'},
                {'t': 'Only the ones that got hot.', 'why': 'Heat is just one clue. The crayon got hot and melted, but it is still wax. Look for a NEW substance.'},
                {'t': 'None of them. They are all melted or bent, just like the crayons.', 'why': 'Check your detector. Rust, a toasted smell and a new gas are brand-new substances, not just new shapes.'},
            ]},
    },
    # ---- Warm-Up (Clue 1): flip-and-pair match + verdict
    'flippair': {
        'afterText': 'Match each thing to what it became', 'kicker': 'Warm-Up game', 'title': 'Two boxes, one question',
        'why': {'icon': '🔗', 'q': 'What makes something “new”?', 't': 'Not a new shape. A new material, with different stuff than you started with. Rust is new. A melted crayon is not.'},
        'todo': ['Flip two cards to find a before and its after.', 'When they match, they lock.', 'Then for each pair, tap same stuff or new stuff.'],
        'matchLine': 'Flip two cards to find a before and its after.',
        'verdictQ': 'For each match, is it the same material or a brand-new one?',
        'verdicts': [{'k': 'same', 'icon': '♻️', 't': 'Same stuff'}, {'k': 'new', 'icon': '⚗️', 't': 'New stuff'}],
        'pairs': [
            {'id': 'crayon', 'before': {'icon': '🖍️', 't': 'Box of crayons'}, 'after': {'icon': '🌈', 't': 'Rainbow slab'}, 'kind': 'same', 'line': 'The crayons melted into one slab. Same wax, new shape.'},
            {'id': 'nail', 'before': {'icon': '🔩', 't': 'Shiny nail'}, 'after': {'icon': '🟫', 't': 'Rusty nail'}, 'kind': 'new', 'line': 'The shiny iron is gone. Reddish-brown rust took its place.'},
            {'id': 'bread', 'before': {'icon': '🍞', 't': 'White bread'}, 'after': {'icon': '🟤', 't': 'Dark toast'}, 'kind': 'new', 'line': 'The bread browned and smells toasted. A new substance.'},
            {'id': 'paper', 'before': {'icon': '📄', 't': 'Sheet of paper'}, 'after': {'icon': '🎊', 't': 'Paper strips'}, 'kind': 'same', 'line': 'Torn into strips, but every piece is still paper.'}],
        'q': 'Two of these made a brand-new material. Which clue tells them apart from the others?',
        'opts': [{'t': 'A new material formed that you can’t turn back, like rust or toast.', 'ok': True},
                 {'t': 'They changed shape the most.', 'miss': 'The torn paper changed shape a lot too, but it is still paper. Shape is not the test.'},
                 {'t': 'They got the hottest.', 'miss': 'The crayon got hot and melted, and it is still wax. Heat alone is not the test.'}],
        'win': 'Rust and toast are new materials. The melted crayon and torn paper are just new shapes. Clue 1!', 'clue': 'flippair'},
    # ---- Part 1 (Clue 2): two-lane compare
    'twolane': {
        'afterText': 'run a melt and a burn side by side', 'kicker': 'Part 1 game', 'title': 'Two lanes, one crayon each',
        'why': {'icon': '🔥', 'q': 'Why run two lanes?', 't': 'Same starting crayon, two different changes. Side by side, it is easy to see which one leaves a new material behind.'},
        'todo': ['Press Run on the melt lane and watch.', 'Press Run on the burn lane and watch.', 'Read the badge at the bottom of each lane.'],
        'runBtn': '▶ Run it',
        'lanes': [
            {'id': 'melt', 'name': 'Melt a crayon', 'kind': 'physical', 'start': {'icon': '🖍️', 't': 'A solid crayon'},
             'steps': [{'icon': '🖍️', 't': 'A solid crayon', 'line': 'Start: one solid wax crayon.'},
                       {'icon': '🫕', 't': 'Melted wax', 'line': 'Warm it. The crayon melts into liquid wax.'},
                       {'icon': '🖍️', 't': 'A crayon again', 'line': 'Let it cool. It hardens back into wax.'}],
             'badge': '♻️ SAME MATERIAL', 'sum': 'Melted, then cooled right back to the same wax. A physical change.'},
            {'id': 'burn', 'name': 'Burn a crayon', 'kind': 'chemical', 'start': {'icon': '🖍️', 't': 'A solid crayon'},
             'steps': [{'icon': '🖍️', 't': 'A solid crayon', 'line': 'Start: the same solid wax crayon.'},
                       {'icon': '🔥', 't': 'Burning', 'line': 'Light it. A flame, smoke and a sharp smell.'},
                       {'icon': '⚫', 't': 'Soot + smoke', 'line': 'Burned out. Black soot and smoke that never come back.'}],
             'badge': '⚗️ NEW SUBSTANCE', 'sum': 'Burning left soot, smoke and gas. Those are new substances. A chemical change.'}],
        'q': 'Both lanes started with the same crayon. Which change made a new substance?',
        'opts': [{'t': 'Only the burn. Soot and smoke are new materials you can’t turn back.', 'ok': True},
                 {'t': 'Both of them, because both changed the crayon.', 'miss': 'The melt lane cooled right back to wax. Nothing new. Only the burn left new stuff.'},
                 {'t': 'Only the melt, because it looked different.', 'miss': 'The melted crayon cooled back to wax. It is the burn that made soot and smoke.'}],
        'win': 'Melting comes back. Burning makes soot and smoke. Only the burn is a chemical change. Clue 2!', 'clue': 'twolane'},
    # ---- Part 2 (Clue 3): evidence detector
    'detector': {
        'afterText': 'run the detector over three real changes', 'kicker': 'Part 2 game', 'title': 'The evidence detector',
        'why': {'icon': '🔦', 'q': 'What does the detector check?', 't': 'The five signs of a new substance. One sign is a hint. Two or more together mean a chemical change really happened.'},
        'todo': ['Pick a change and press Scan.', 'Watch which of the five lights turn on.', 'Scan all three, then answer.'],
        'scanBtn': '🔦 Scan it',
        'lights': [{'k': 'color', 'icon': '🎨', 't': 'Color you can’t reverse'}, {'k': 'gas', 'icon': '🫧', 't': 'New gas / bubbles'},
                   {'k': 'light', 'icon': '🔥', 't': 'Smoke or light'}, {'k': 'heat', 'icon': '🌡️', 't': 'Heat'}, {'k': 'smell', 'icon': '👃', 't': 'A new smell'}],
        'cases': [
            {'id': 'fire', 'icon': '🪵', 't': 'A log burning in a campfire', 'img': 'images/30-02-campfire.jpg', 'alt': 'A real campfire: orange flames and burning logs in a stone fire pit.', 'on': ['color', 'light', 'heat', 'smell'], 'verdict': 'chemical',
             'line': 'The wood turned to black ash, with flame, heat and a smoky smell. Four signs.'},
            {'id': 'fizz', 'icon': '🧪', 't': 'Baking soda + vinegar', 'img': 'images/30-02-fizz.jpg', 'alt': 'A beaker of baking soda and vinegar fizzing up into white foam.', 'on': ['gas', 'heat'], 'verdict': 'chemical',
             'line': 'A new gas bubbled out and the cup turned cold. The fizz left a new powder. Two signs.'},
            {'id': 'melt', 'icon': '🍦', 't': 'Ice cream melting', 'on': [], 'verdict': 'physical',
             'line': 'It melted into a puddle, but it is the same ice cream. Freeze it and it comes back. Zero signs.'}],
        'readChem': 'Chemical change: a new substance formed.', 'readPhys': 'Physical change: same material.',
        'credit': CRED_DET,
        'q': 'How do you tell a chemical change from a physical one?',
        'opts': [{'t': 'Look for the signs of a new substance. Two or more signs means a chemical change.', 'ok': True},
                 {'t': 'A chemical change is always the fastest one.', 'miss': 'Speed is not the test. Rust is slow and it is still chemical. Count the signs instead.'},
                 {'t': 'Any change that gets warm is chemical.', 'miss': 'Melting ice cream can warm up and it is still ice cream. Heat is just one of the five signs.'}],
        'win': 'Count the signs of a new substance. Two or more means a chemical change. Clue 3!', 'clue': 'detector'},
    # ---- Part 4 = the old Explore (Clue 4): judge the art show
    'judgeshow': {
        'afterText': 'new substance, or same stuff in a new shape', 'kicker': 'Part 3 game', 'title': 'Judge the art show',
        'why': {'icon': '🎨', 'q': 'How do you judge fairly?', 't': 'Not by how fancy it looks. By the evidence. Read what you can observe, then decide if the material itself is new.'},
        'todo': ['Tap an entry to inspect it.', 'Read what you can observe.', 'Rule: new substance, or same stuff?'],
        'verdicts': [{'k': 'new', 'icon': '⚗️', 't': 'New substance'}, {'k': 'same', 'icon': '♻️', 't': 'Same stuff'}],
        'entries': [
            {'id': 'crayon', 'icon': '🌈', 't': 'Rainbow crayon', 'verdict': 'same', 'why': 'Melted wax that cooled into a new shape. Melt it again and it is the same wax.',
             'ev': ['Crayons melted into one slab', 'Same colors, same wax', 'You can melt it and pour it again']},
            {'id': 'wire', 'icon': '🟫', 't': 'Rusted-wire sculpture', 'img': 'images/30-02-rust.jpg', 'alt': 'Close-up of reddish-brown rust spreading across a metal surface.', 'verdict': 'new', 'why': 'The shiny iron is gone. Rust (iron oxide) is a brand-new material.',
             'ev': ['Went in shiny silver', 'Came out reddish-brown', 'The rust won’t rub off']},
            {'id': 'marsh', 'icon': '🍢', 't': 'Toasted-marshmallow diorama', 'verdict': 'new', 'why': 'Browning is a chemical change. You can’t un-toast a marshmallow.',
             'ev': ['White marshmallows turned brown', 'A new toasted smell', 'They went crisp and can’t go back']},
            {'id': 'paper', 'icon': '🎊', 't': 'Torn-paper collage', 'verdict': 'same', 'why': 'Torn into many pieces, but every scrap is still paper. Only the shape changed.',
             'ev': ['Paper torn into pieces', 'Every piece is still paper', 'No new smell or color']},
            {'id': 'fizz', 'icon': '🌋', 't': 'Baking-soda fizz sculpture', 'img': 'images/30-02-fizz.jpg', 'alt': 'Baking soda and vinegar fizzing up into foam in a beaker.', 'verdict': 'new', 'twist': True, 'twistNote': 'It looks like plain dried paste, but a new gas formed. That is chemical.',
             'ev': ['Looks like a dull white crust now', 'But it bubbled and fizzed', 'A new gas (carbon dioxide) came out']}],
        'q': 'Which entries truly made a NEW substance?',
        'opts': [{'t': 'The rusted wire, the toasted marshmallows, and the fizz sculpture.', 'ok': True},
                 {'t': 'Only the ones that look the most different.', 'miss': 'The fizz sculpture looks plain, but a new gas formed. Looks are not the test.'},
                 {'t': 'All five entries.', 'miss': 'The crayon and the torn paper only changed shape. Same wax, same paper.'}],
        'credit': CRED_JS,
        'win': 'Rust, toasting and fizzing each made a new material. The crayon and the torn paper did not. Clue 4!', 'clue': 'judgeshow'},
    # ---- after the solve (the wow): award the ribbon + real-photo gallery
    'ribbon': {
        'after': '.fs-solve', 'lockLine': 'Crack the case first, then award the ribbon.', 'kicker': 'Case 30 · the big finish', 'title': 'Award the Amazing Chemistry ribbon',
        'why': {'icon': '🎀', 'q': 'Why does the ribbon matter?', 't': 'It goes to the one entry whose material truly became something new. That is real chemistry, not just a new shape.'},
        'todo': ['Look at the close-up evidence photos.', 'Drag the ribbon onto the true chemical change (or tap the ribbon, then the entry).'],
        'gallery': [
            {'img': 'images/30-02-rust.jpg', 'alt': 'Reddish-brown rust spreading across a metal surface.', 'cap': 'Rust: a new reddish-brown material'},
            {'img': 'images/30-02-char.jpg', 'alt': 'Black, charred fragments of burnt wood.', 'cap': 'Char: wood turned to black carbon'},
            {'img': 'images/30-02-toast.jpg', 'alt': 'Two slices of browned toast.', 'cap': 'Browning: a new toasted substance'},
            {'img': 'images/30-02-mold.jpg', 'alt': 'Oranges covered in blue-green mold.', 'cap': 'Rot: mold makes new substances'}],
        'credit': CRED_RIB,
        'awardQ': 'Which entry earns the Amazing Chemistry ribbon?',
        'winnerId': 'wire',
        'entries': [{'id': 'crayon', 'icon': '🌈', 't': 'Rainbow crayon'}, {'id': 'wire', 'icon': '🟫', 't': 'Rusted wire'},
                    {'id': 'paper', 'icon': '🎊', 't': 'Torn paper'}, {'id': 'fizz', 'icon': '🌋', 't': 'Fizz sculpture'}],
        'missAward': 'Check the evidence. That one changed shape, but is its material truly new? Pick the clearest new substance.',
        'win': 'Ribbon awarded! The rusted wire made a brand-new material, iron oxide. Case 30 is closed, and so is the year.'},
    'exploreMod': 'judgeshow',
    'quizKicker': '',
    'quizMiss': {
        'q1': {'B': 'Getting smaller is a physical change. The strongest sign of a chemical change is a NEW substance.', 'C': 'Moving is a physical change. Look for a brand-new material instead.'},
        'q2': {'A': 'Rust is not paint. It is a new substance made from iron, air and water.', 'C': 'Rust is NOT the same as iron. The shiny iron turned into a new reddish-brown material.'},
        'q3': {'A': 'Cutting bread just changes its shape. It is still bread. That is physical.', 'B': 'Melting chocolate is physical. It is still chocolate, and it can harden again.'}},
    'flags': {
        'ans-1': [
            {'label': 'one chemical change', 're': 'burn|wood|rust|iron|bread|toast|baking soda|vinegar|fizz|cook|marshmallow|fire'},
            {'label': 'two pieces of evidence', 'any': ['color', 'smoke', 'light', 'flame', 'heat', 'smell', 'gas', 'bubble', 'fizz', 'brown', 'black', 'ash', 'reddish', 'rust'], 'min': 2},
            {'label': 'the new substance', 're': 'rust|ash|smoke|soot|toast|carbon dioxide|gas|new substance|iron oxide|char'}],
        'ans-3': [
            {'label': 'one concept', 're': 'energy|sound|wave|motion|speed|matter|magnet|change|rust|chemical|physical|mass|force|heat|light|water|ecosystem|adaptation|property'},
            {'label': 'why it surprised you', 'any': ['because', 'surprised', 'did not know', "didn't know", 'never knew', 'thought', 'cool', 'amazing', 'wow', 'so '], 'min': 1}],
        'cer-4': [
            {'label': 'your claim', 're': 'agree|disagree|wrong|right|true|not true|false|not always|not every|does not|doesn’t|some are slow'},
            {'label': 'two pieces of evidence', 'any': ['rust', 'slow', 'weeks', 'months', 'fast', 'firework', 'burn', 'fizz', 'bubble', 'brown', 'toast', 'smell', 'gas', 'color', 'smoke', 'heat'], 'min': 2},
            {'label': 'your reasoning', 're': 'because|so |this shows|that shows|this means|that means|which means|proves|since'}]},
    'minWords': {'ans-1': 15, 'ans-3': 15, 'cer-4': 30},
    'hints': {
        'ans-1': ['Pick one: burning wood, iron rusting, baking bread, or baking soda and vinegar.',
                  'What two signs showed a new substance? What new material formed?',
                  'Try: When ___ changes, I see ___ and ___. The new substance is ___.'],
        'ans-3': ['Think back over the whole year: energy, sound, motion, matter, magnets, changes.',
                  'Pick the ONE thing that surprised you most.',
                  'Try: I was surprised that ___, because I used to think ___.']},
    'scholar': {},
    'planner': {
        'before': 'cer-4', 'title': 'Your claim and two pieces of evidence',
        'rows': [
            {'label': '1. Pick your side', 'options': ['I agree', 'I disagree'], 'pick': 1},
            {'label': '2. Pick two pieces of evidence from the lesson', 'pick': 2, 'options': [
                'Rust takes weeks or months to form, and it is still a chemical change.',
                'Burning a crayon is fast and makes soot and smoke, a chemical change.',
                'Baking soda and vinegar fizz quickly into a new gas.',
                'Fireworks explode in a second.']}],
        'note': 'Tap your side and two facts. Then write your reasoning in your own words.'},
    'slots': {
        'welcome': {'label': 'Welcome · the last lesson', 'length': '40–50 s'},
        'warmup': {'label': 'Warm-Up · two boxes (Clue 1)', 'length': '15–20 s',
                   'script': 'Dr. Nair here. Two boxes came off that hot truck. Flip the cards to match each thing to what it became. Then for every match, tap same stuff or new stuff. The rainbow crayon came right back. Watch what the rusty wire does.'},
        'vocab': {'label': 'Word Wall', 'length': '30–45 s'},
        'lesson': {'label': 'The Lesson', 'length': '25–35 s'},
        'part1': {'label': 'Part 1 · two lanes (Clue 2)', 'length': '15–20 s',
                  'script': 'Two lanes, one crayon each. Press Run on the melt lane, then on the burn lane. One cools right back to wax. The other leaves soot and smoke that never come back. Read the badge at the bottom of each lane.'},
        'part2': {'label': 'Part 2 · the evidence detector (Clue 3)', 'length': '20–30 s',
                  'script': 'Pick a change and press Scan. Watch the five lights. Each real sign lights up: a color you cannot reverse, a new gas, smoke or light, heat, a new smell. Two or more lights mean a new substance formed.'},
        'part3': {'label': 'Part 2 continued', 'length': '15–20 s'},
        'explore': {'label': 'Part 3 · judge the art show (Clue 4)', 'length': '20–30 s',
                    'script': 'Time to judge the art show. Open each entry and read its evidence. Then rule: new substance, or same stuff. Do not trust the look. One entry fools the eye, so let the evidence decide.'},
        'quiz': {'label': 'Self-Check', 'length': '15–20 s'},
        'assignment': {'label': 'Assignment · crack the case', 'length': '20–30 s'},
        'partb': {'label': 'Part B', 'length': '30 s'},
        'partc': {'label': 'Part C · your year-end portfolio', 'length': '30 s'},
        'evidence': {'label': 'Use your evidence · CER', 'length': '15–20 s'},
        'closing': {'label': 'The year is done', 'length': '25–35 s', 'notes': 'Celebrate the whole year; this is the final lesson. No next-lesson tease.'},
    },
    'videoOff': [],
    'lensVoice': False,
    'camera': {'max': 8, 'huntTitle': 'Bonus: can you snap all 4 shots on this list?', 'missions': [
        'Both boxes matched, with your same/new rulings (Warm-Up)',
        'The burn lane showing its NEW SUBSTANCE badge (The Lesson)',
        'The detector with four lights on for the campfire (The Lesson)',
        'The Amazing Chemistry ribbon on the winning entry (Assignment)']},
    'sketch': {'tip': P['sketch']['tip'], 'prompts': ['The rusty wire sculpture', 'A burning crayon making soot', 'Your favorite science moment of the year'],
               'inline': [{'id': 'partc', 'afterPart': 'C', 'kicker': 'Part C · draw and label your favorite science moment', 'required': True, 'minLabels': 3,
                           'prompts': ['Draw your favorite science moment from the year', 'Label what is happening', 'Add the science word that goes with it']}]},
    'hlCoach': copy.deepcopy(Q['hlCoach']),
    'specimen': {'kicker': 'Specimen collected', 'stamp': 'CASE CLOSED', 'icon': '🎀',
                 'name': 'The Amazing Chemistry ribbon', 'line': 'You cracked Case 30 and closed the art show. The Amazing Chemistry ribbon goes in your Field Notebook. (A specimen is something a scientist keeps.) That was the last case of the year. Nicely done, scientist!'},
    'notebookTitle': 'Unit 7 · Waves, Patterns & Changes',
    'notebook': copy.deepcopy(O['notebook']) + [{'lesson': '30.02', 'icon': '🎀', 'name': 'The Amazing Chemistry ribbon'}],
    'rankLine': P['rankLine'],
    'lensWin': 'All six words are sorted. The art show thanks you!',
    'inputs': [
        {'id': 'tab1', 'type': 'swap', 'find': {'sel': '.tab-btn[data-tab="vocab"]'}, 'swap': ['📚 Vocabulary', '🌅 Warm-Up']},
        {'id': 'fs-warm', 'type': 'frame', 'find': {'sel': '#tab-vocab .fs-game[data-mod="flippair"]'},
         'label': 'Warm-Up: two boxes', 'q': 'Warm-Up: which box held a new material, and how I could tell.', 'title': 'My two-box notes', 'compact': True,
         'fields': [{'t': 'The crayon', 'icon': '♻️', 'ph': 'The melted crayon is ___ (same / new) because ___.'},
                    {'t': 'The wire', 'icon': '⚗️', 'ph': 'The rusty wire is ___ (same / new) because ___.'},
                    {'t': 'So', 'icon': '💡', 'ph': 'A new material means ___.'}]},
        {'id': 'fs-partc', 'type': 'frame', 'find': {'sel': '#tab-assignment p', 'text': 'one question'},
         'label': 'Part C: my year-end portfolio', 'q': 'Part C: my favorite topic, three things I learned, and a question for 5th grade.', 'title': 'My scientist portfolio',
         'fields': [{'t': 'Favorite topic', 'icon': '⭐', 'ph': 'My favorite science topic this year was ___'},
                    {'t': 'Three things I learned', 'icon': '🧠', 'ph': '1. ___  2. ___  3. ___'},
                    {'t': 'A question for 5th grade', 'icon': '❓', 'ph': 'One thing I still want to explore is ___'}]},
        {'id': 'fs-cer', 'type': 'cer', 'target': 'cer-4', 'find': {'sel': 'textarea#cer-4'},
         'reminder': 'Claim = what you think is true. Evidence = facts from the lesson that prove it. Reasoning = how the evidence proves your claim.',
         'parts': [{'k': 'C', 't': 'Claim', 'ask': 'Do all chemical changes happen fast?', 'ph': 'I agree / I disagree because…'},
                   {'k': 'E', 't': 'Evidence', 'ask': 'Two facts from the lesson. Tap them in the planner above, or type them.', 'ph': 'One fact is… Another fact is…', 'rows': 3},
                   {'k': 'R', 't': 'Reasoning', 'ask': 'How do those facts prove your claim?', 'ph': 'This shows that…', 'rows': 3}]},
        {'id': 'relabel', 'type': 'relabel', 'map': {'ans-1': 'Part B · Question 5', 'ans-3': 'Part B · Question 6', 'cer-4': 'Use Your Evidence (CER)'}},
        {'id': 'sw-check', 'type': 'swap', 'find': {'sel': 'p', 'text': 'Tap to toggle'}, 'swap': [' Tap to toggle.', '']},
        {'id': 'sw-circle', 'type': 'swap', 'find': {'sel': '.card-head-title', 'text': 'Revisit Our Key Question'}, 'swap': ['Revisit Our Key Question', 'Back to the Big Question']},
    ],
}
STUDIO_IMG = {
    'satellite': 'images/18-02-florida-satellite.jpg',
    'liftoff': 'images/18-02-liftoff.jpg',
    'launch': 'images/18-02-launch.jpg',
    'chrysalis': 'images/14-01-monarch-chrysalis.jpg',
    'heattile': 'images/27-02-heat-tile-oven.jpg',
    'libertycopper': 'images/29-01-liberty-copper-face.jpg',
    'libertygreen': 'images/29-01-liberty-green.jpg',
    'campfire': 'images/30-02-campfire.jpg',
    'toast': 'images/30-02-toast.jpg',
    'mold': 'images/30-02-mold.jpg',
}
# only public-domain / CC0 images here, so the “(public domain)” caption the engine writes into the .pptx is accurate
PHOTOS = [
    {'img': 'satellite', 'cap': 'Florida from space (NASA)', 'tag': 'place'},
    {'img': 'chrysalis', 'cap': 'A monarch chrysalis (NPS)', 'tag': 'big'},
    {'img': 'liftoff', 'cap': 'A rocket lifting off on fire and smoke (NASA)', 'tag': 'ex1'},
    {'img': 'launch', 'cap': 'A space shuttle climbing on a bright flame (NASA)', 'tag': 'ex2'},
    {'img': 'libertycopper', 'cap': 'Shiny copper, new and bright (public domain)', 'tag': 'ex1'},
    {'img': 'libertygreen', 'cap': 'The Statue of Liberty, turned green — a new substance (CC0)', 'tag': 'ex2'},
    {'img': 'heattile', 'cap': 'A NASA heat-shield tile (NASA)', 'tag': 'why'},
    {'img': 'campfire', 'cap': 'Wood burning in a campfire (public domain)', 'tag': 'ex1'},
    {'img': 'toast', 'cap': 'Browned toast — bread becomes a new substance (public domain)', 'tag': 'ex2'},
    {'img': 'mold', 'cap': 'Moldy oranges — rotting makes new substances (public domain)', 'tag': 'big'},
]
CR = [
    {'k': 'place', 'icon': '🎬', 'name': 'Title slide', 'short': 'Title', 'ask': 'Add a title line for your presentation.', 'hint': 'A short line under your topic, like “What I learned this year.”', 'starter': 'My presentation is about {name}.'},
    {'k': 'big', 'icon': '💡', 'name': 'The big idea', 'short': 'Big idea', 'ask': 'What is the main science idea, in one sentence?', 'hint': 'One clear sentence a friend could understand.'},
    {'k': 'ex1', 'icon': '🔎', 'name': 'My first example', 'short': 'Example 1', 'ask': 'Give one clear example, with a detail.', 'hint': 'Name a real thing and tell one detail about it.'},
    {'k': 'ex2', 'icon': '🧪', 'name': 'My evidence', 'short': 'Evidence', 'ask': 'Add a second example or a piece of evidence.', 'hint': 'Add a number, a name, or a “because.”'},
    {'k': 'why', 'icon': '⭐', 'name': 'Why it matters', 'short': 'Why', 'ask': 'Why does this matter, or what surprised you?', 'hint': 'Tell why it is cool or important to you.'},
    {'k': 'end', 'icon': '❓', 'name': 'My big question', 'short': 'Question', 'ask': 'Finish with a question you still have.', 'hint': 'One thing you want to explore in 5th grade.'},
]
NOTES_YEAR = {
    'place': ['Name your presentation. Try “My Year as a Scientist.”', 'Put your own name on this slide as the presenter.'],
    'big': ['Think about the whole year: energy, sound, motion, matter, magnets, changes.', 'Pick the ONE idea you most want to teach.'],
    'ex1': ['Pick a favorite lesson or investigation.', 'Name a real thing you studied and one detail.'],
    'ex2': ['Add a fact, a number, or a “because.”', 'What evidence did you collect this year?'],
    'why': ['What surprised you most this year?', 'Why does this science matter in real life?'],
    'end': ['Real scientists never run out of questions.', 'What do you want to explore next year?'],
}
NOTES_CHANGE = {
    'place': ['Name your presentation, like “A Chemical Change I Can Explain.”', 'Pick ONE chemical change: rusting, burning, cooking, or rotting.'],
    'big': ['A chemical change makes one or more NEW substances.', 'Say what change you will explain.'],
    'ex1': ['Name the starting material and what it became.', 'Example: shiny iron becomes reddish-brown rust.'],
    'ex2': ['Name TWO pieces of evidence (color, gas, smoke, heat, smell).', 'Add a “because” to show your thinking.'],
    'why': ['How is this change different from a physical change?', 'Why is it a NEW material, not just a new shape?'],
    'end': ['What chemical change do you still wonder about?', 'Where have you seen one at home?'],
}
D['studio'] = {
    'heading': '🎬 Your Year-End Presentation',
    'lede': 'Build a short slide show, add your own voice, and present it. Pick a topic, make 6 slides, then download a real PowerPoint (or a video) to turn in on Canvas.',
    'lib': 'assets/sparkle/lib/pptxgen.bundle.js',
    'words': 30, 'minWords': 5, 'minutes': 2, 'maxRecord': 30,
    'deckKicker': 'My year-end science presentation',
    'steps': ['Pick a topic', 'Build 6 slides', 'Practice', 'Download'],
    'pickLead': 'Step 1: Pick what you want to present. Each topic has its own bank of real, public-domain photos (or upload your own).',
    'notesLead': '📒 Idea notes for {park}',
    'notesTip': 'These are just ideas. Say it in your own words.',
    'img': STUDIO_IMG,
    'criteria': CR,
    'intro': {
        'title': 'What makes a good slide?',
        'points': ['One big idea on each slide.', 'A few words, not a paragraph. Your voice tells the rest.',
                   'A picture that matches your words.', 'Your own voice, so it sounds like you.'],
        'img': 'libertygreen', 'imgCap': 'The Statue of Liberty turned green',
        'good': {'kicker': '⚗️ A chemical change', 'text': 'Copper turns green over many years. The green is a new substance called patina.', 'why': '✅ Strong: one clear idea, a real example, and a picture.'},
        'bad': {'kicker': 'Changes', 'text': 'Things change. It is cool. There are lots of changes everywhere and stuff happens.', 'why': '🚫 Weak: no real example, no detail, and no picture.'},
        'go': 'Got it — let me build my slides'},
    'tips': {
        'title': 'Present like a scientist',
        'items': ['Face your audience, not the screen.', 'Point to your picture when you talk about it.',
                  'Say one or two sentences per slide, slowly and clearly.', 'End with your question. Real scientists always have one.'],
        'who': 'You have 2 minutes. That is plenty if you keep each slide short.',
        'go': "I'm ready — present"},
    'teacher': [{'id': 'ans-1', 'label': 'Part B · Question 1'}, {'id': 'ans-3', 'label': 'Part B · Question 2'}, {'id': 'cer-4', 'label': 'Use Your Evidence (CER)'}],
    'parks': [
        {'k': 'year', 'name': 'My Year as a Scientist', 'short': 'my year', 'state': 'Florida', 'color': '#2D6A4F',
         'cover': 'satellite', 'coverAlt': 'Florida from space: green land, white clouds and blue sea',
         'names': ['energy', 'sound', 'wave', 'waves', 'motion', 'speed', 'matter', 'magnet', 'magnets', 'rust', 'rusting', 'chemical', 'physical', 'evidence', 'change', 'changes', 'force', 'heat', 'light', 'investigation', 'scientist', 'crayon', 'property'],
         'photos': PHOTOS, 'notes': NOTES_YEAR},
        {'k': 'change', 'name': 'A Chemical Change I Can Explain', 'short': 'my change', 'state': '', 'color': '#8A3F26',
         'cover': 'libertygreen', 'coverAlt': 'The Statue of Liberty, turned green from patina',
         'names': ['rust', 'rusting', 'burn', 'burning', 'cook', 'cooking', 'rot', 'rotting', 'gas', 'smoke', 'smell', 'color', 'evidence', 'new substance', 'chemical', 'iron oxide', 'ash', 'soot', 'patina', 'copper', 'bubble', 'fizz'],
         'photos': PHOTOS, 'notes': NOTES_CHANGE},
    ],
}

D['hlCoach']['practice'] = {
    'q': 'Practice: tap the 3 to 5 words that matter most in this sentence.',
    'text': 'A chemical change makes a new substance, and the evidence proves it.',
    'key': ['chemical', 'change', 'new', 'substance', 'evidence'],
    'small': ['a', 'and', 'the', 'it', 'makes'],
    'model': 'A scientist might highlight “new substance” and “evidence proves it”. Those words hold the big idea.'}
D['hlCoach']['tips'][2] = ['🎯', 'Look for answers to the Big Question.', 'Ask yourself: did a brand-new material form, or just a new shape?']
D['cues'] = {
    'warmup': [{'at': '^boxes', 'sel': '.fs-fp-board', 'fx': 'pop', 'scroll': True},
               {'at': '^match', 'sel': '[data-mod="flippair"] .fs-todo li', 'i': 0, 'fx': 'trace'},
               {'at': '^tap', 'sel': '.fs-fp-verd', 'fx': 'glow'},
               {'at': '^wire', 'sel': '.fs-fp-card', 'i': 3, 'fx': 'point'}],
    'part1': [{'at': '^lanes', 'sel': '.fs-lane-wrap', 'fx': 'pop', 'scroll': True},
              {'at': '^Run', 'sel': '.fs-lane-run', 'i': 0, 'fx': 'point'},
              {'at': '^badge', 'sel': '.fs-lane', 'i': 1, 'fx': 'glow', 'tag': 'read this'}],
    'part2': [{'at': '^Scan', 'sel': '.fs-det-go', 'fx': 'point', 'scroll': True},
              {'at': '^lights', 'sel': '.fs-det-lights', 'fx': 'pop'},
              {'at': '^sign', 'sel': '.fs-det-light', 'i': 0, 'fx': 'reveal'},
              {'at': '^two', 'sel': '.fs-count', 'fx': 'glow'}],
    'explore': [{'at': '^entry', 'sel': '.fs-js-row', 'fx': 'pop', 'scroll': True},
                {'at': '^evidence', 'sel': '.fs-js-ev', 'fx': 'trace'},
                {'at': '^rule', 'sel': '.fs-js-verd', 'fx': 'glow'},
                {'at': '^fools', 'sel': '.fs-js-tab', 'i': 4, 'fx': 'point', 'tag': 'the twist'}],
}
D['cueWords'] = json.load(open('cuewords.json', encoding='utf-8')) if os.path.exists('cuewords.json') else {}
json.dump(D, open('data.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(F, open('fixes.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote data.json and fixes.json:', len(F), 'fixes')
# budget counter (oao-audio-budget): G4 science = 1,400 credits per lesson; scripts written to <= 95% (1,330). Nothing generated from week 25 on.
clips = {k: v['script'] for k, v in D['slots'].items() if v.get('script')}
tot = sum(len(t) for t in clips.values())
for k, t in clips.items(): print(f'  {k:10} {len(t):4}')
print(f'this page: {tot} / 1400 credits ({tot/1400:.0%}), scripts only, 0 generated')
assert tot <= 1330, tot
json.dump(clips, open('clip-scripts.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
