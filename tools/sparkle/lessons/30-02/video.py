#!/usr/bin/env python3
"""Writes video.json (Video Studio plan) for 30.02 · The Ribbon Judge (Case 30 part 2, Dr. Priya Nair). The LAST lesson of the year.
Scripts only era (week 25 on): no crew clips generated yet, so no script says "Press Listen". [ON SCREEN: X] must match a part label (emoji stripped),
a Word Wall word, or Confetti."""
import json
C_CASE, C_GREEN, C_PURP, C_RED, C_BLUE, C_GOLD = '#7A5BB5', '#2F7A55', '#5A3B92', '#C8553D', '#2D7AA6', '#B8860B'
S = {}
S['welcome'] = {'label': 'Welcome · the last lesson', 'length': '40–50 s', 'want': True, 'parts': [
    {'label': '🎀 The judge’s card', 'tag': 'CASE 30 · PART 2', 'title': 'The Ribbon Judge', 'col': C_CASE,
     'rows': [['Star piece', 'The saved rainbow crayon'], ['The prize', 'One Amazing Chemistry ribbon'], ['Your job', 'Find the real new substance']]},
    {'label': '❓ The question', 'tag': 'THE QUESTION', 'title': 'Which change truly made something new?', 'col': C_RED, 'body': 'A new material, not just a new shape.'}],
    'script': '(Hold up a plain nail and a rusty one.) Same nail, a few weeks apart. One of these is a brand-new material. Welcome to the last lesson of the year.\n\n[ON SCREEN: The judge’s card]\nWe saved the art show yesterday. The melted crayons were only a physical change. But the freight company is back, saying OTHER entries became new materials too.\n\n[ON SCREEN: The question]\nThe judge has one Amazing Chemistry ribbon. Find four clues today, and you decide which entry truly made something new.'}
S['warmup'] = {'label': 'Warm-Up · two boxes (Clue 1)', 'length': '40–50 s', 'want': True, 'parts': [
    {'label': '🔗 Two boxes', 'tag': 'WARM-UP GAME', 'title': 'Match each thing to what it became', 'col': C_BLUE,
     'rows': [['🖍️', 'Crayons → rainbow slab'], ['🔩', 'Shiny nail → rust'], ['🍞', 'Bread → toast']]},
    {'label': '⚗️ New stuff', 'tag': 'THEN DECIDE', 'title': 'Same stuff, or new?', 'col': C_GREEN, 'body': 'A new shape is not a new material.'}],
    'script': '(Crumple a piece of paper, then hold up a burnt match.) One of these is still the same stuff. One is not.\n\n[ON SCREEN: Two boxes]\nFlip the cards to match each thing to what it became. The crayons melted into a slab. The shiny nail turned to rust.\n\n[ON SCREEN: New stuff]\nThen, for every match, tap same stuff or new stuff. Watch for the ones you can’t turn back. That is Clue one.'}
S['part1'] = {'label': 'Part 1 · two lanes (Clue 2)', 'length': '30–40 s', 'want': False, 'parts': [
    {'label': '🔥 Two lanes', 'tag': 'PART 1 GAME', 'title': 'Melt a crayon, or burn one', 'col': C_GOLD,
     'rows': [['♻️', 'Melt → cools back to wax'], ['⚗️', 'Burn → soot and smoke']]}],
    'script': '(Hold up a crayon.) Same crayon, two different changes. Let’s run them side by side.\n\n[ON SCREEN: Two lanes]\nPress Run on the melt lane. It melts, then cools right back to wax. Press Run on the burn lane. It leaves soot and smoke that never come back. Read the badge at the bottom of each lane and you have Clue two.'}
S['part2'] = {'label': 'Part 2 · the evidence detector (Clue 3)', 'length': '40–50 s', 'want': True, 'parts': [
    {'label': '🔦 The detector', 'tag': 'PART 2 GAME', 'title': 'Five lights, five signs', 'col': C_PURP,
     'rows': [['🎨', 'Color you can’t reverse'], ['🫧', 'A new gas'], ['🔥', 'Smoke or light'], ['👃', 'A new smell']]},
    {'label': '🔎 Evidence', 'tag': 'THE RULE', 'title': 'Two or more signs', 'col': C_GREEN, 'body': 'Count the signs of a new substance.'}],
    'script': '(Sniff the air and wrinkle your nose.) A burnt-toast smell is a clue. A new smell means new stuff.\n\n[ON SCREEN: The detector]\nPick a change and press Scan. Watch the five lights. A campfire log lights up four of them. Melting ice cream lights up none.\n\n[ON SCREEN: Evidence]\nHere is the rule: two or more signs means a new substance formed. That is a chemical change, and Clue three.'}
S['explore'] = {'label': 'Part 3 · judge the art show (Clue 4)', 'length': '40–50 s', 'want': True, 'parts': [
    {'label': '🎨 Judge the show', 'tag': 'PART 3 GAME', 'title': 'Five entries, one ribbon', 'col': C_CASE,
     'rows': [['🟫', 'Rusted wire'], ['🍢', 'Toasted marshmallows'], ['🌈', 'Rainbow crayon'], ['🌋', 'Fizz sculpture']]},
    {'label': '🔎 Evidence', 'tag': 'DON’T TRUST THE LOOK', 'title': 'The evidence decides', 'col': C_RED, 'body': 'One entry fools the eye.'}],
    'script': '(Squint at something, then hold up a magnifying glass.) A good judge looks past how fancy it is.\n\n[ON SCREEN: Judge the show]\nOpen each entry and read what you can observe. Then rule: new substance, or same stuff in a new shape?\n\n[ON SCREEN: Evidence]\nWatch out. One entry looks plain and boring, but a new gas formed. Let the evidence decide, not the look. That is your last clue.'}
S['assignment'] = {'label': 'Assignment · crack the case', 'length': '35–45 s', 'want': True, 'parts': [
    {'label': '🔓 Crack the case', 'tag': 'TOP OF THE ASSIGNMENT', 'title': 'Which changes made a new substance?', 'col': C_CASE, 'body': 'Four clues, then award the ribbon.'},
    {'label': '✍️ Your work', 'tag': 'WHAT TO DO', 'title': 'Three places to work', 'col': C_GOLD,
     'rows': [['Part B', 'Two short answers'], ['Part C', 'Your year-end portfolio'], ['CER', 'Claim, evidence, reasoning']]}],
    'script': '[ON SCREEN: Crack the case]\nUse your four clues to settle it, then drag the Amazing Chemistry ribbon onto the entry that truly became new.\n\n[ON SCREEN: Your work]\nNext, two short answers. For Part C, fill in your year-end portfolio: your favorite topic, three things you learned, and a question for fifth grade. Then draw and label your favorite science moment. Last comes your CER.'}
S['evidence'] = {'label': 'Use your evidence · CER', 'length': '35–45 s', 'want': True, 'parts': [
    {'label': '💬 The claim', 'tag': 'USE YOUR EVIDENCE', 'title': 'A classmate says…', 'col': C_RED, 'body': '“All chemical changes happen fast, like fireworks.”'},
    {'label': '🧩 The planner', 'tag': 'PLAN BEFORE YOU WRITE', 'title': 'Claim · Evidence · Reasoning', 'col': C_PURP,
     'rows': [['1', 'Tap I agree or I disagree.'], ['2', 'Tap two pieces of evidence.'], ['3', 'You write the reasoning.']]}],
    'script': '(Snap your fingers, then mime something slow.) Fast like a firework? Or slow like rust?\n\n[ON SCREEN: The claim]\nA classmate says all chemical changes happen fast. Think about rust, which takes weeks, and think about a fizz that happens in a second.\n\n[ON SCREEN: The planner]\nTap your side and two pieces of evidence. Then explain in your own words how they prove your claim. Try starting with: This shows that.'}
S['closing'] = {'label': 'The year is done', 'length': '30–40 s', 'want': True, 'parts': [
    {'label': '🎀 Your specimen', 'tag': 'FIELD NOTEBOOK', 'title': 'The Amazing Chemistry ribbon', 'col': C_GOLD, 'body': 'Finish the checklist to stamp CASE CLOSED.'},
    {'label': '🎓 The whole year', 'tag': 'YOU DID IT', 'title': 'A real scientist now', 'col': C_GREEN, 'body': 'Energy, waves, motion, matter, magnets, changes.'}],
    'script': '(Clap once and smile.) That is the last case of the year.\n\n[ON SCREEN: Your specimen]\nFinish your checklist and the Amazing Chemistry ribbon goes into your Field Notebook.\n\n[ON SCREEN: Confetti]\n\n[ON SCREEN: The whole year]\nLook how far you have come. Energy, waves, motion, matter, magnets, and changes. You can observe, predict, test, and prove things with evidence now. Keep asking questions. I’ll see you in fifth grade.'}
S['quiz'] = {'label': 'Self-Check', 'length': '15–20 s', 'want': False, 'parts': [],
    'script': 'Quick check: three questions, one at a time. It’s not graded. If you miss one, read the hint and try again.'}
S['vr'] = {'label': 'VR activity · Build the Amazing Chemistry Exhibit', 'length': '40–50 s', 'want': False, 'slug': 'g4sci-30-2-vr', 'parts': [{'label': '🥅 Your mission', 'tag': 'VR FIELD MISSION', 'title': 'Build the Amazing Chemistry exhibit', 'col': C_CASE, 'rows': [['🔗', 'Rust, toasted marshmallow, fizz — the new substances'], ['🕯️', 'A melted candle — only a new shape'], ['🎀', 'Award the ribbon + name the evidence']]}, {'label': '📸 Turn it in', 'tag': 'ON CANVAS', 'title': 'Photo of the exhibit + ribbon sign', 'col': C_GREEN, 'body': 'Snap the three new-substance entries with the Amazing Chemistry ribbon and the evidence, then submit it to the 30.02 VR assignment.'}], 'script': 'It’s Dr. Priya Nair. We saved the art show — the melted crayons were only a physical change. But Sunshine Freight says other entries truly became new materials in that hot truck, and the judge has one Amazing Chemistry ribbon to give.\n\n[ON SCREEN: Your mission]\nGo to the National Library and build the exhibit: a rusted nail, a toasted marshmallow and a fizzing beaker, plus a melted candle. Say which ones made a new substance and the evidence — a new color, a brown char, a new gas you can’t undo.\n\n[ON SCREEN: Turn it in]\nPut the ribbon by the three chemical changes, take a photo and submit it. No headset today? Try the undo test on the page instead — and that’s the last case of the year!'}
V = {'slots': S, 'pics': {}, 'other': ['vocab', 'lesson', 'partb', 'partc']}
json.dump(V, open('video.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('video.json written:', sum(1 for s in S.values() if s.get('want')), 'recommended videos')
