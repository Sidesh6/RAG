from docx import Document

# Create a new Document
doc = Document()
doc.add_heading('Document: 4-4-2 Football Formation', 0)

# Overview
doc.add_heading('Overview of the 4-4-2', level=1)
doc.add_paragraph(
    'The 4-4-2 is a classic association-football formation consisting of four defenders, '
    'four midfielders, and two forwards. It is known for its balance between defense and attack, '
    'relying on two compact “banks of four” and a partnership of strikers.'
)

# Basic structure
doc.add_heading('Basic structure and positions', level=1)
doc.add_paragraph('Back four (defence line):')
doc.add_paragraph(
    '- Two centre-backs and two full-backs that form a compact defensive block, often narrowing '
    'when the ball is in wide areas.', style='List Bullet'
)
doc.add_paragraph('Midfield four:')
doc.add_paragraph(
    '- Two central midfielders supported by two wide midfielders (wingers) who provide width and '
    'crosses.', style='List Bullet'
)
doc.add_paragraph('Front two (attack line):')
doc.add_paragraph(
    '- Two centre-forwards who press defenders, hold up play, and finish chances.', style='List Bullet'
)

# Core principles
doc.add_heading('Core tactical principles', level=1)
doc.add_paragraph(
    'Compactness: The two banks of four reduce central gaps, making it harder for opponents to '
    'play through the middle and forcing them wide.'
)
doc.add_paragraph(
    'Width and direct play: Wide midfielders and full-backs stretch the pitch; crosses and direct '
    'balls to the strikers are central attacking patterns.'
)
doc.add_paragraph(
    'Pressing and transitions: The two strikers press opposing centre-backs, while the midfield four '
    'can move as a compact unit to shield the defence and quickly transition on the counter.'
)

# Responsibilities by unit
doc.add_heading('Responsibilities by unit', level=1)

doc.add_heading('Defence (back four)', level=2)
doc.add_paragraph(
    '- Centre-backs mark central attackers, deal with crosses, and occasionally carry the ball or '
    'switch play to the far side.', style='List Bullet'
)
doc.add_paragraph(
    '- Full-backs track wide attackers, support the midfield in build-up, and overlap the wide '
    'midfielders to deliver crosses.', style='List Bullet'
)

doc.add_heading('Midfield (midfield four)', level=2)
doc.add_paragraph(
    '- Central midfielders cover defensively, connect the back line to the front two, and can act as '
    'deep-lying playmakers or box-to-box runners.', style='List Bullet'
)
doc.add_paragraph(
    '- Wide midfielders stay wide to stretch the opposition, cut inside, make runs behind, or combine '
    'with the forwards and full-backs.', style='List Bullet'
)

doc.add_heading('Attack (front two)', level=2)
doc.add_paragraph(
    '- The striker pairing can include one target man and one mobile finisher, or two complementary '
    'forwards who rotate and press the back line.', style='List Bullet'
)
doc.add_paragraph(
    '- They hold up long balls, create space by dropping or drifting, and screen passes to the '
    'opposition pivot.', style='List Bullet'
)

# Strengths
doc.add_heading('Strengths of the 4-4-2', level=1)
doc.add_paragraph(
    '- Defensive solidity: Two banks of four create a compact shape and reduce central penetration.',
    style='List Bullet'
)
doc.add_paragraph(
    '- Clear roles: Each player has a relatively well-defined job, which aids coordination and '
    'instincts in high-intensity moments.', style='List Bullet'
)
doc.add_paragraph(
    '- Effective counterattacks: Direct play to the two strikers, supported by wide runs, suits quick '
    'transitions.', style='List Bullet'
)

# Weaknesses
doc.add_heading('Weaknesses and limitations', level=1)
doc.add_paragraph(
    '- Midfield numerical disadvantage: With only two central midfielders, a 4-4-2 can be overrun by '
    'a 4-2-3-1 or 4-3-3 that overloads the centre.', style='List Bullet'
)
doc.add_paragraph(
    '- Dependency on width: If wide midfielders or full-backs are isolated or pressed, the team can '
    'become narrow and predictable.', style='List Bullet'
)
doc.add_paragraph(
    '- Requires disciplined work rate: All players must track back and maintain shape, especially in '
    'modern, high-pressing systems.', style='List Bullet'
)

# Tactical variations
doc.add_heading('Tactical variations of 4-4-2', level=1)
doc.add_paragraph(
    '- Flat 4-4-2: All four midfielders line up horizontally, prioritizing balance and compactness.',
    style='List Bullet'
)
doc.add_paragraph(
    '- Diamond 4-4-2: One holding midfielder, two wide midfielders, and one advanced central midfielder '
    'in front of them, creating a diamond in midfield.', style='List Bullet'
)
doc.add_paragraph(
    '- 4-4-1-1 / 4-4-2 with a free-roaming ten: One forward drops deeper into midfield, acting as a '
    'link between the midfield and the second striker.', style='List Bullet'
)

# RAG section
doc.add_heading('Coaching and RAG-friendly representation', level=1)
doc.add_paragraph(
    'For a RAG model, this content can be stored as semantic chunks such as:'
)
doc.add_paragraph(
    '- 4-4-2-overview – definition and basic structure.', style='List Bullet'
)
doc.add_paragraph(
    '- 4-4-2-defence-roles – responsibilities of back four.', style='List Bullet'
)
doc.add_paragraph(
    '- 4-4-2-midfield-roles – central and wide midfield duties.', style='List Bullet'
)
doc.add_paragraph(
    '- 4-4-2-attack-roles – striker partnership and pressing.', style='List Bullet'
)
doc.add_paragraph(
    '- 4-4-2-strengths-and-weaknesses – pros and cons.', style='List Bullet'
)
doc.add_paragraph(
    '- 4-4-2-variations – flat, diamond, 4-4-1-1, etc.', style='List Bullet'
)
doc.add_paragraph(
    'Each chunk should include key phrases like “4-4-2 formation”, “two banks of four”, “striker '
    'partnership”, “midfield numerical disadvantage”, and “counterattacking football” so the RAG '
    'retriever can quickly match relevant segments to user queries.'
)

# Save document
doc.save('4-4-2_formation_rag_document.docx')
print("DOCX file created: 4-4-2_formation_rag_document.docx")