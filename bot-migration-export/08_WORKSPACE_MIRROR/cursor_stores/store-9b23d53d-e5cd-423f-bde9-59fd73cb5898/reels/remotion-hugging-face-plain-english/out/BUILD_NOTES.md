# Build notes remotion-hugging-face-plain-english (2026-11-02 PKT)
- Built for the 2026-11-03 slot ig #12, approved by tech expert 2026-11-02 18:14 PKT. Topic bank row marked USED.
- Theme ai-purple; hook A = CARD (struck "Train it from scratch" -> "Grab it from the Hub"; note "huggingface.co" fades in at "scratch?" to break the frame-0 hold)
- Motions: SHELF (3 Hub shelves fill: Models Llama/BERT/Whisper, Datasets IMDB/SQuAD/Wiki, Spaces Chat/Image/Voice), glowing COUNTER 0 -> 3,206,533 models (sub "huggingface.co, 2 Nov 2026"), TYPING app.py (transformers pipeline, output strip "label: POSITIVE"). Patterns: strike-card, checklist (MODEL CARD 3/3), rail (Hub / Model card / pipeline()).
- Engine changes (backups *.bak_20261102_nov3 / *.bak_20261102_noteat): new motions shelf + growbars, multi-line typing, counter subAt/sub2At/maxSize, strike lineAt/noteAt, checklist start; build.py relative cue fields + nested '@' for cols/bars.
- Gate changes (backups): caption_bounds.py now uses the per-row background from the side margins (fixes a false FAIL on vertical-gradient themes like ai-purple: it read the lighter gradient top at y=150 as a caption). Re-checked on laptop-specs and uuid Reels: same PASS results. tech_terms.py adds developer, cybersecurity, data science, Hugging Face, transformers.
SOURCES:
- Hugging Face model count 3,206,533, read from the https://huggingface.co/models header on 2026-11-02 at 18:15 PKT (on screen as "3,206,533 ... huggingface.co, 2 Nov 2026"; voice and caption say "over 3.2 million").
- Code checked against the current transformers release (5.22.1 on PyPI, 2 Nov 2026): pipeline("sentiment-analysis") is a supported alias of text-classification in transformers/pipelines/__init__.py; it returns label POSITIVE for "I love this!" with the default model. https://huggingface.co/docs/transformers/main_classes/pipelines
- Model cards: https://huggingface.co/docs/hub/model-cards  Spaces: https://huggingface.co/docs/hub/spaces-overview
- Code on screen (rev 2): 8 lines at 50px, no backslash, model= on its own line; still 3 steps (import, pick task+model, pass text) as the voice says.

REVISION 2 (tech expert REVISE ~85, 2026-11-02 PKT):
- 0:16-0:18 counter: full-width 884px card; "models on the Hub" / "huggingface.co" on its own line / "read 2 Nov 2026" pill; lines fade in whole (no half-typed "huggingf").
- 0:00-0:03 hook: red scribble removed; icon now sits in a clean rounded vector badge, the strike line runs straight across the text only.
- 0:06-0:07 shelf: all three shelves with dashed empty slots visible from the first frame; Models, Datasets, Spaces fill by 0:09; each column header pops and glows when the voice names it (0:11.2 / 0:11.7 / 0:12.9).
- 0:34-0:38 summary rail: scaled 1.4x (130px badges, 70px titles), spans the full card width.
- Code: no backslash. Valid multi-line call with model= on its own line (implicit string concatenation inside the call), JetBrains Mono 50px (>=48):
    from transformers import (
        pipeline)
    clf = pipeline(
      "sentiment-analysis",
      model="distilbert/"
      "distilbert-base-uncased-"
      "finetuned-sst-2-english")
    clf("I love this!")
  Executed on the box with transformers 5.2.0: [{'label': 'POSITIVE', 'score': 0.99988}]. The concatenated id equals distilbert/distilbert-base-uncased-finetuned-sst-2-english (HF API: text-classification, DistilBertForSequenceClassification).

REVISION 3 (tech expert rev2 note, 2026-11-02 PKT):
- 0:17-0:18 date pill: the pill now auto-sizes to its text (inline-flex, max-content width, nowrap, 40px side padding), so the full "read 2 Nov 2026" sits inside with padding. The words reveal 0.15s apart, so the whole pill is complete by about 0:18.0. Frame grabs at 17.0 / 17.5 / 18.2s show the full "read 2 Nov 2026" inside the pill.
