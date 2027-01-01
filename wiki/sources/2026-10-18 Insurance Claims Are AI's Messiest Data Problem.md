---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/retrieval/ai-engineer/2026-10-18-insurance-claims-are-ais-messiest-data-problem-denys-linkov]]"]
related: ["[[Retrieval Engineering]]", "[[Document Parsing]]", "[[Entity Resolution]]", "[[Long Context]]", "[[LLM-as-Judge]]", "[[Agent Benchmarks]]", "[[Human-in-the-Loop]]", "[[Text-to-Query]]", "[[Small Language Models]]"]
supersedes: []
superseded_by: []
tags: [retrieval, document-parsing, insurance, evals, entity-resolution]
aliases: [Insurance Claims Are AI's Messiest Data Problem, What Unstructured Data Unlocks for Insurance AI Programs]
---

A 44-minute workshop at AI Engineer New York (12 October 2026; posted 18 October 2026) by Denys Linkov, SVP of AI at Wisedocs, which processes complex medical claims for insurers, on why claims data is the biggest barrier and opportunity for insurance AI. He walks a workers' compensation claim through the data mess (duplicates, commingled patients, faxes, 8 GB PDFs, conflicting measurements), then three phases: clean data, within-document analysis (missing records, conflicting diagnoses), and cross-claim insights. It includes MLCR, a medical long-context reasoning benchmark Wisedocs built with Artificial Analysis and judged by a three-model panel. The examples are synthetic or illustrative as stated on the slides. Video: https://www.youtube.com/watch?v=W4pnzOURwHQ

## Key Points

### The unfinished digital transformation

![[raw/assets/retrieval/ai-engineer/2026-10-18-insurance-claims-are-ais-messiest-data-problem-denys-linkov/00-03-44.jpg]]

- AI arrived in 2023–24 before most companies finished cloud migrations, big data or a clean data lake. Paper and fax are still in the loop (slide 03:44): 7.6% of US hospitals had a basic EHR in 2008 (41% by 2014), 89% of organizations still used a fax machine in 2019, and fax is a $7B+ market (02:17–04:42) ([[raw/retrieval/ai-engineer/2026-10-18-insurance-claims-are-ais-messiest-data-problem-denys-linkov]]).
- Forms are not standardized: each US state has its own workers' compensation intake form, and versions change (04:42–05:32) ([[raw/retrieval/ai-engineer/2026-10-18-insurance-claims-are-ais-messiest-data-problem-denys-linkov]]).

![[raw/assets/retrieval/ai-engineer/2026-10-18-insurance-claims-are-ais-messiest-data-problem-denys-linkov/00-08-12.jpg]]

- "We all want clean data": an executive's question ("assign this ankle-injury patient to a nearby, affordable doctor with top-50% outcomes") is one SQL query only if the data already exists structured (slide 08:12); most enterprises cannot even choose a new AI vendor in a week because of governance and security (06:21–08:50) ([[raw/retrieval/ai-engineer/2026-10-18-insurance-claims-are-ais-messiest-data-problem-denys-linkov]]). See [[Text-to-Query]].

### How a claim works

![[raw/assets/retrieval/ai-engineer/2026-10-18-insurance-claims-are-ais-messiest-data-problem-denys-linkov/00-09-46.jpg]]

- The talk covers property and casualty (about a $1 trillion premium market), mainly casualty: auto, general and product liability, workers' compensation. Adjudication takes weeks at best and years at worst; litigated claims run far longer (slide 09:46, NCCI figures) (08:53–10:33) ([[raw/retrieval/ai-engineer/2026-10-18-insurance-claims-are-ais-messiest-data-problem-denys-linkov]]).
- One diagnosis, many handoffs: specialists, coverage checks, utilization review, treatment, billing, explanation of benefits, payment, continued treatment. He lists about 15 breakdown points (slide 11:40), among them duplicate records, records commingled with other patients, poor scans, adjusters multitasking hundreds of claims, high turnover and retirement, conflicting diagnoses, missing records and fraud (10:33–12:07) ([[raw/retrieval/ai-engineer/2026-10-18-insurance-claims-are-ais-messiest-data-problem-denys-linkov]]).

![[raw/assets/retrieval/ai-engineer/2026-10-18-insurance-claims-are-ais-messiest-data-problem-denys-linkov/00-13-32.jpg]]

- An illustrative workers' comp claim (a shoulder strain, 22 days from injury to payment) has six document sets and 22 pages in which no two share a format, and the same shoulder is measured three times with three results (flexion 110°, 125°, 135°) (slides 12:06, 13:32) (12:07–13:46) ([[raw/retrieval/ai-engineer/2026-10-18-insurance-claims-are-ais-messiest-data-problem-denys-linkov]]).
- Litigation adds opposite incentives (slide 15:14): plaintiff lawyers earn 9–15% (California workers' comp) to 33–40% (other personal injury) and move fast on volume, and the plaintiff side adopted AI faster; "the weaker your data setup, the more effective high volume becomes", including repeated and fraudulent claims (13:46–15:36) ([[raw/retrieval/ai-engineer/2026-10-18-insurance-claims-are-ais-messiest-data-problem-denys-linkov]]).

### Phase 1: clean data

![[raw/assets/retrieval/ai-engineer/2026-10-18-insurance-claims-are-ais-messiest-data-problem-denys-linkov/00-19-04.jpg]]

- Duplicates can be 50% or more of records in some jurisdictions, partly on purpose (resending to chase a slow claim). Records get commingled with other patients ("Bob Joe and Bob Joe Jr."), a HIPAA violation that can change a decision. Causes (slide 19:04): copy-paste between patients and visits, EMR data that is a mess (each hospital implements its EMR differently, with strange nested fields), and difficult UX, so staff fax or send PDFs instead (15:50–19:04) ([[raw/retrieval/ai-engineer/2026-10-18-insurance-claims-are-ais-messiest-data-problem-denys-linkov]]). See [[Entity Resolution]].
- Detecting duplicates protects your own data pool and removes the incentive to resend the same claim with different dates (19:04–20:14) ([[raw/retrieval/ai-engineer/2026-10-18-insurance-claims-are-ais-messiest-data-problem-denys-linkov]]).

![[raw/assets/retrieval/ai-engineer/2026-10-18-insurance-claims-are-ais-messiest-data-problem-denys-linkov/00-20-14.jpg]]

- One record can run past 50,000 pages (50 PDFs of 1,000 pages each, slide 20:14); he found an 8 GB PDF in their database, with images, X-ray reports and ultrasounds. It crashes most PDF viewers and cannot be handed to a model as "take a look at my 10-page PDF" (20:14–21:25) ([[raw/retrieval/ai-engineer/2026-10-18-insurance-claims-are-ais-messiest-data-problem-denys-linkov]]). See [[Long Context]].

### Phase 2: within-document analysis

![[raw/assets/retrieval/ai-engineer/2026-10-18-insurance-claims-are-ais-messiest-data-problem-denys-linkov/00-21-24.jpg]]

- "Identify the document graph" (slide 21:24): a progress note references three downstream records; the lumbar X-ray is "not in file", the shoulder ultrasound is found on page 1,302, and only 3 of 5 billed physiotherapy sessions have notes. An adjuster with 200 claims cannot track that, so the system flags it (21:25–22:43) ([[raw/retrieval/ai-engineer/2026-10-18-insurance-claims-are-ais-messiest-data-problem-denys-linkov]]). See [[Document Parsing]].

![[raw/assets/retrieval/ai-engineer/2026-10-18-insurance-claims-are-ais-messiest-data-problem-denys-linkov/00-22-42.jpg]]

- Conflicting diagnoses (slide 22:42): three clinicians give three answers for one ankle injury (sprain with no surgery and 6 PT visits, torn ligament with surgery, minor tear with 20 PT visits); the insurer refers to an independent medical examination (IME), sets reserves before the answer is known, and manages the IME provider (22:43–23:37) ([[raw/retrieval/ai-engineer/2026-10-18-insurance-claims-are-ais-messiest-data-problem-denys-linkov]]).

### MLCR: benchmarking models on medical records

![[raw/assets/retrieval/ai-engineer/2026-10-18-insurance-claims-are-ais-messiest-data-problem-denys-linkov/00-23-42.jpg]]

- MLCR (Medical Long Context Reasoning), built with Artificial Analysis: six tiers of questions, from easy (date and mechanism of injury) to compound ones (surgical history, capacity) and a tier-6 compound hallucination check where the question assumes something that is not in the record. Tiers 1–3 are released as an open dataset; a private set hosted by Artificial Analysis limits benchmark gaming; results are on the Artificial Analysis site (23:37–25:16) ([[raw/retrieval/ai-engineer/2026-10-18-insurance-claims-are-ais-messiest-data-problem-denys-linkov]]). See [[Agent Benchmarks]].

![[raw/assets/retrieval/ai-engineer/2026-10-18-insurance-claims-are-ais-messiest-data-problem-denys-linkov/00-25-18.jpg]]

- Judging (slide 25:18): a conciseness gate with a generous threshold, then a panel of three judges (Opus 4.8, GPT-5.5, Gemini 3.1 Pro) each scoring accuracy (precision: every stated fact correct) and completeness (recall: all key facts present) against a human expert-validated answer, with a 2-of-3 majority vote; an answer counts as correct only if both accurate and complete. A follow-up post describes the judge calibration (25:18–27:24) ([[raw/retrieval/ai-engineer/2026-10-18-insurance-claims-are-ais-messiest-data-problem-denys-linkov]]). See [[LLM-as-Judge]].
- Results: at release the best accuracy was about 20%; a few months later the top models scored about 75% at very high reasoning, with Anthropic models leading the chart; GPT models were very accurate but omitted key information, Anthropic models were more complete at slightly lower accuracy; completeness "is still not solved across most model providers". Cost per task is plotted against score as a Pareto frontier (25:46–27:06) ([[raw/retrieval/ai-engineer/2026-10-18-insurance-claims-are-ais-messiest-data-problem-denys-linkov]]).
- "If upstream your data is incorrect and you start using it downstream, you haven't gained anything": calibrate every step and involve the experts who can verify (27:24–28:03) ([[raw/retrieval/ai-engineer/2026-10-18-insurance-claims-are-ais-messiest-data-problem-denys-linkov]]).

### Phase 3: insights across claims

- A mid-size insurer may collect $1B in premiums and pay out 20,000 claims a year. Once each claim is extracted, portfolio questions open up: where people get treatment (travelling or local), which lawyers, doctors and chiropractors work together, which diagnoses co-occur (mapped to ICD codes), how providers' prices spread and grow (one example: 10% a year for a treatment), and counterfactuals for network changes (28:19–32:21) ([[raw/retrieval/ai-engineer/2026-10-18-insurance-claims-are-ais-messiest-data-problem-denys-linkov]]).

![[raw/assets/retrieval/ai-engineer/2026-10-18-insurance-claims-are-ais-messiest-data-problem-denys-linkov/00-32-20.jpg]]

- Written back to the company data lake (slide 32:20), structured claim fields (injury date, ICD-10 and CPT codes, billed and paid amounts, impairment percentage) feed other lines of business, underwriting explainability and "100s of AI applications" (32:21–33:16) ([[raw/retrieval/ai-engineer/2026-10-18-insurance-claims-are-ais-messiest-data-problem-denys-linkov]]).

![[raw/assets/retrieval/ai-engineer/2026-10-18-insurance-claims-are-ais-messiest-data-problem-denys-linkov/00-33-16.jpg]]

- "What we get when the data is ready" (slide 33:16, marked "illustrative sample rates, not measured results"): days to close 120 → 84, loss ratio 72% → 66%, suspected fraud 5% → 3% of paid, complex files fully reviewed 10% → 90% (33:16–33:44) ([[raw/retrieval/ai-engineer/2026-10-18-insurance-claims-are-ais-messiest-data-problem-denys-linkov]]).

### The processing stack (Q&A)

- OCR and images first, then NLP and extraction models (VLMs sometimes, a standard entity-extraction model often works), classifiers, a summary layer that is human-verified, then analysis layers: "an abstraction pattern that concentrates the density of information as you go up", verified at several points by models and people (34:11–35:24) ([[raw/retrieval/ai-engineer/2026-10-18-insurance-claims-are-ais-messiest-data-problem-denys-linkov]]). See [[Document Parsing]].
- LLMs are not the answer to everything: classification and extraction differ from complex decisions, and Wisedocs trained its own models for cost, accuracy and fewer hallucinations, after a long period of "token max reasoning for every problem" (41:06–42:28) ([[raw/retrieval/ai-engineer/2026-10-18-insurance-claims-are-ais-messiest-data-problem-denys-linkov]]). See [[Small Language Models]].
- Onboarding: sample files the customer is working on or back-testing, compare what the system extracted with what they want (which date on the intake form: injury or report?), then a pilot and the integrations (36:56–38:18) ([[raw/retrieval/ai-engineer/2026-10-18-insurance-claims-are-ais-messiest-data-problem-denys-linkov]]).
- Regulation: the system always requires a human in the loop to decide; it surfaces insights such as "on page 2 and page 20 there's a difference of diagnosis". A human in the loop "removes like 70% of the regulatory concerns", and the rest is answered by not building a black box and keeping things auditable (38:18–39:45) ([[raw/retrieval/ai-engineer/2026-10-18-insurance-claims-are-ais-messiest-data-problem-denys-linkov]]). See [[Human-in-the-Loop]].
- A long-tenured worker's file needs its full history rebuilt across name changes, moves and providers, under turnaround requirements from a few hours (Texas, as stated) to 7 or 21 days elsewhere (42:55–43:50) ([[raw/retrieval/ai-engineer/2026-10-18-insurance-claims-are-ais-messiest-data-problem-denys-linkov]]). See [[Entity Resolution]].

## Entities

- Wisedocs, Denys Linkov and Artificial Analysis have no pages. NAIC, NCCI, HIPAA and the judge models (Opus 4.8, GPT-5.5, Gemini 3.1 Pro) are plain mentions.

## Concepts

- [[Retrieval Engineering]], [[Document Parsing]], [[Entity Resolution]], [[Long Context]], [[Agent Benchmarks]], [[LLM-as-Judge]], [[Human-in-the-Loop]], [[Text-to-Query]], [[Small Language Models]].

## Notable Quotes

- "The weaker your data setup, the more effective high volume becomes." (slide 15:14)
- "If upstream your data is incorrect and you start using it downstream, you haven't gained anything." (27:24)

## Transcript Corrections

- 00:12 "Dennis" → Denys (title, slide)
- 00:58 "Wisdocs", "WiseDocs" → Wisedocs (title, slide)
- 03:44 "An Engineer SF" → AI Engineer SF (context)
- 23:42 "artificial analysis" → Artificial Analysis (slide, VOCABULARY.md)
- 23:21 "independent medical evaluation" → independent medical examination (IME) (slide "IME"; Inference: standard term)
- 27:52 "at Ed Most Talks" → "at most talks" (context)
- 01:43 "spouse insurance" [?] (unclear; left out)
- 41:06 "decision APIs in Jv", "Javis" [?] (unclear model or product name; left out)

## Open Questions

- The cross-claim network and co-occurrence views were shown on redacted real data; those frames were dropped and only the patterns are compiled.
- Possible source for a new line (enterprise): governance and security slowing AI vendor selection, and claims data as an enterprise-wide asset.
- "Jv" / "Javis" (41:06–42:28) [?]: what the questioner asked about is unclear.
