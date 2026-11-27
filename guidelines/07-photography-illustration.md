# 07 · Photography and illustration

## Photography

Amakomaya photography shows **real people in real places**, with dignity and consent. It should feel like being trusted into someone's life, not like a stock catalogue.

### Principles

| Do | Don't |
| --- | --- |
| Real mothers, families, FCHVs, midwives and health workers in Nepal | Western stock models, staged hospital corridors |
| Natural light, warm tones, eye-level or slightly below | Harsh flash, cold blue grading, looking down on subjects |
| Moments of connection: counselling, a phone call, a home visit, a group session | Suffering, poverty or fear used to provoke pity |
| Women as active agents — asking, deciding, leading | Women only as passive recipients |
| Diversity of age, ethnicity, region (Himal, Pahad, Terai), ability | One "typical" face for all of Nepal |
| Technology in context: a phone in a hand, a tablet at a health post | Screens with fake data, glowing sci-fi interfaces |

### Consent and safeguarding (mandatory)

1. Written informed consent in Nepali for every identifiable person; parental consent for minors.
2. Explain where the image will appear; allow withdrawal at any time.
3. Never photograph during labour, examination or emergencies without explicit consent and a clinical reason.
4. Do not show faces of survivors of violence, people with sensitive diagnoses, or anyone who asks not to be shown.
5. Never pair an identifiable person's photo with health conditions they do not have.
6. Store consent forms alongside originals; delete images when consent expires.

### Treatment

- No filters, heavy retouching or skin lightening.
- Crop to a clear subject; leave calm space for text where needed.
- Logos on photos: white logo on dark areas, full-color only on light calm areas.
- Optional: mask hero images with the peak frame (`graphics/shapes/peak-frame.svg`).

This repository does not include photographs; build a vetted library from Amakomaya's own field work under these rules.

## Illustration

![Illustrations](../graphics/illustrations/png/mother-child.png)

Use illustration where photography would be intrusive or impossible: sensitive topics, danger signs, app onboarding, abstract ideas like interoperability.

| Rule | Detail |
| --- | --- |
| Figures | Faceless; bodies are filled peaks (the shawl/sari silhouette); round heads |
| Skin tones | Range of South Asian tones: `#6E4430`, `#8D5A3B`, `#A8714C`, `#C58B62` |
| Color | Flat brand colors only; one Marigold accent per scene |
| Line | No outlines; strokes only for small details |
| Backgrounds | Cream with soft hills, sun or seed shape |
| Babies | Only when the message is about newborn care — not as decoration |
| Avoid | Gradients, cartoon faces, exaggerated features, caste or ethnic stereotypes |

Files in [`graphics/illustrations`](../graphics/illustrations): `mother-child`, `health-worker-visit`, `community`, `climate-care`, `connected-care`. Build new scenes with [`scripts/build_illustrations.py`](../scripts/build_illustrations.py) so proportions stay consistent.
