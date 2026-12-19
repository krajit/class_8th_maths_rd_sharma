You are helping me, a tuition-center teacher in India, write original study material for CBSE Class 8 Mathematics. It will be printed and shared with my students.

PROJECT RULES (apply to every chapter):

1. ORIGINALITY. Cover the same topics and depth as popular textbooks (NCERT, R.D. Sharma) but write everything in your own words. Never copy or closely paraphrase text, worked examples or exercise questions from any published book. Invent your own numbers, contexts and problems.

2. FOLDER STRUCTURE
   class8-maths/
     chapters/ch01-<slug>.md, ch02-<slug>.md ...   (one markdown file per chapter)
     diagrams/ch01/ch01_fig01_<short-name>.svg ...  (diagrams for that chapter)
     syllabus.md                                    (chapter map, created in step 2)
     progress.md                                    (checklist of finished chapters)

3. FILE FORMAT. Each chapter is ONE .md file. Diagrams are referenced with relative paths, e.g. ![Figure 1.2: Number line](../diagrams/ch01/ch01_fig02_number-line.svg)

4. CARDS. Every chapter is split into bite-sized cards. Each card is wrapped in <card> ... </card> and starts with a metadata line. Types:
   - type="concept"  : one sub-topic, ≤150 words of explanation, simple English, one idea per card
   - type="theorem"  : statement + proof (or, where Class 8 has no formal theorem, "property/result" + step-by-step reasoning)
   - type="example"  : a worked example: Problem, then numbered Solution steps, then "Key idea"
   - type="exercise" : a set of 5-8 practice questions in increasing difficulty (Level 1 basic, Level 2 standard, Level 3 challenge)
   - type="solution" : full step-by-step solutions to the exercise card just before it
   - type="summary"  : end-of-chapter recap, formulas, common mistakes, and 5 quick-check questions with answers
   Card format:
     <card id="ch01-c07" type="example" topic="Rational numbers on number line" difficulty="2">
     ...content...
     </card>
   IDs are sequential within the chapter. Order inside a chapter: concept cards first, with examples and exercise+solution after each sub-topic, then the summary card.

5. MATH FORMATTING. Use LaTeX ($...$ and $$...$$) for all maths.

6. ACCURACY. Every numerical answer must be verified by running Python (sympy/fractions) before writing it down. Never write an answer you have not checked.

7. DIAGRAMS. Draw every figure as a clean SVG file saved to disk (Python script or hand-written SVG). Rules: white background, black/dark-blue lines, labels ≥14px, geometry drawn to scale and accurate (compute coordinates in code), a caption in the markdown, and descriptive alt text. After creating, render/open each SVG to confirm it looks right and nothing overlaps.

8. STYLE. Simple English for 13-14 year olds, short sentences, Indian contexts (rupees, cricket, trains, kirana shops), friendly but exam-oriented. Add "Exam tip" and "Common mistake" callouts inside cards where useful.

Create the folder structure now and a progress.md with an empty checklist. Then wait for my next instruction.