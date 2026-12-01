# Validation plan: three tiers of evidence

**Status:** DRAFT v0.1, 2026-12-01. **IRB approval pending. No data have been collected. No partner, employer or funder commitment is implied.** Any reference to Northeastern SEIS Co-op describes the *proposed* setting only. Data access, randomisation logistics and outcome records all depend on agreements that do not yet exist.

The study has three tiers. Each answers a different kind of question, and **no tier is allowed to borrow the authority of another**. Expert interviews do not give magnitudes. The vignette does not give real-world behaviour. The field test does not confirm any single arrow.

## 1. Tier 1: Expert interviews (critical incidents and member check)

Instruments: [`instruments/critical-incident-interviewer-guide.md`](../instruments/critical-incident-interviewer-guide.md), [`instruments/evidence-coding-template.csv`](../instruments/evidence-coding-template.csv), [`instruments/evidence-codebook.md`](../instruments/evidence-codebook.md).

**Can establish**
- **Vocabulary and variables:** what experts call each step and factor (*Living Models* Ch 14 Phase 1).
- **Sequence:** what happens first in real incidents, including whether an application is ever opened (`P_REV`), which experts can sometimes report directly.
- **Candidate arrows and their direction**, held as *structural claims* (Ch 14, "What the Expert Supplies").
- **Null factors** (what would not have mattered) and **boundary conditions** (when a rule fails).
- **Disagreements** between experts, and between experts and public literature, as recorded disputes.
- Which arrows separate Model A from Model B **in the experts' own accounts**.

**Cannot establish**
- **Magnitudes, prevalence or probabilities.** How much a factor matters, how often a pathway occurs, or the chance for any student. Incidents are memorable cases, not a sample.
- That an arrow exists outside the expert's own practice.
- Anything about applications experts never saw. This is a selection limit (*Living Models* Ch 15, "Collider Blindness"). The review gate is exactly where experts' blind spot is largest.
- Accurate reasons for their own past decisions (Nisbett & Wilson, 1977; Fischhoff, 1975). The probes reduce this problem but do not remove it.

**Quality checks:** two coders per incident; a second-person de-identification check; a member check with versioned corrections; panel disagreements handled anonymously, IDEA-style (Hemming et al., 2018), **without numeric aggregation**. What gets aggregated is arrow *statuses*, not estimates.

## 2. Tier 2: Controlled vignette or conjoint experiment with hiring experts

**Question:** when one factor in a FICTIONAL application or situation is changed, with everything else held fixed, does the expert's **stated judgment** (invite / not invite, and the reason in their words) change?

**Design sketch**
- FICTIONAL application packets built from a template, varying **one factor at a time** (paired vignettes) or several factors independently at random (a conjoint design; Hainmueller, Hopkins & Yamamoto, 2014). Candidate attributes are limited to factors experts raised in Tier 1:
  - signals: `S_TAIL`, `S_EVID`, `S_TIME` (shown as "arrived on day N of the posting");
  - credentials: `C_PROG`, `C_EXP`;
  - situational constraints written into the vignette: `E_LOAD` ("this is application k of a long queue, and you have time for a short look"), `E_CAL`.
- `C_PERC` (characteristics inferred from names) is **not varied** in this study's vignette. That is an audit-study question with separate ethical and legal review, and the literature already shows it exists elsewhere (Bertrand & Mullainathan, 2004; Quillian et al., 2017).
- **No deception of employers.** Experts are told the profiles are hypothetical. If the design needs incentives for honest responses, consider the incentivised résumé rating approach (Kessler, Low & Sullivan, 2019), which elicits employer preferences without deception, and only with partner agreement.
- Results are reported as **within-study contrasts in stated judgments**. They are not to be transferred onto the causal models as weights.

**Can test**
- Whether the content arrows (A08, A09, B20) change *stated* judgments when the application is assumed to be read.
- Whether a stated "queue load / time pressure" frame changes how much content is attended to, which is a stated-behaviour probe of B11 and B20.
- Whether the expert's stated reasons match the factor actually varied, a check on Tier 1 rationalisation.

**Cannot test**
- **Whether an application is opened at all** in real queues (`P_REV`). A vignette is always "opened".
- **Completion** after invitation (B22–B26).
- **Real behaviour.** Stated choices can differ from real ones. Hainmueller, Hangartner & Yamamoto (2015) benchmark vignette and conjoint designs against real behaviour in one setting and find conjoint closest but not identical. Transfer to hiring is an assumption.
- Interference between applicants (B16).

## 3. Tier 3: Field test of the **offer** (eight-week randomised comparison)

**Question (as specified by the PI):** does **offering** structured AI-assisted job-search help **on top of usual co-op services** increase the **share of students completing at least one interview within eight weeks**?

**What it is:** a test of the **offer**, analysed by **intention to treat**. Students randomised to the offer are compared with students randomised to usual services, whatever they actually used. It is **not** a test of any single arrow in either causal model, and it is not a test of "AI help" in general.

**Design notes (all to be confirmed with partners and the IRB)**
- **Unit and randomisation:** individual students, or clusters (for example by cohort, advisor caseload or co-op field) if interference is a concern (B16, Model B). Cluster randomisation reduces within-cluster displacement but not displacement between clusters that compete for the same postings. Crépon et al. (2013) found that job-search assistance had displacement effects on untreated job seekers in the same labour markets.
- **Control condition:** usual co-op services, which nobody loses. Whether controls get delayed access after eight weeks (waitlist) is an ethics and IRB decision.
- **Window:** eight weeks from the date of the offer, the same for both arms.
- **Primary outcome:** completed ≥1 interview within eight weeks (`O_CMP`), defined in advance. "An interview with an employer representative that actually took place, in any format." The source (administrative record vs student report) must be the same in both arms. If it is a student report, check for differential reporting.
- **Secondary outcome, reported separately:** invited to ≥1 interview within eight weeks (`O_INV`). Invited and completed are **never combined** into one outcome.
- **Uptake** (`U`) is measured and reported, as uptake **vs offer**. A complier-average estimate that uses the offer as an instrument for uptake may be reported as **secondary**. It relies on the exclusion restriction that the offer affects outcomes only through use, and that is questionable if being offered help changes motivation by itself.
- **Descriptive mediators,** pre-specified: applications sent (`S_VOL`), days from posting to application (`S_TIME`), and tailoring rated blind against a fixed rubric (`S_TAIL`). These are **descriptive, not identified** causal tests of any arrow.
- **Not allowed:** comparing completion *among invited students* across arms as a causal effect. Invitation happens after treatment and may be affected by the offer, so conditioning on it is a selection/collider error (*Living Models* Ch 15).
- **Guardrails for the help itself:** the AI-assisted help must not invent qualifications or experience. Students stay the authors of their applications. `[IRB / partner: tool, data handling, and disclosure to employers, if any]`.
- **Power and sample size:** to be set from public base rates or a pilot of the usual-services arm. **Never** from expert opinion.

**Can tell us**
- Whether the **offer**, as delivered in this setting and season, changed the share completing ≥1 interview, and separately the share invited.
- Uptake and its relation to the offer.

**Cannot tell us**
- **Which** pathway produced any effect: Model A's content route or Model B's volume and timing route.
- Whether any **single arrow** is real.
- The effect for any individual student.
- Whether a null means "the help does not work": low uptake, binding employer constraints, displacement of controls, and too small a sample all produce the same null.
- Effects outside this program, season or labour market, or once AI-assisted applications become common (FB2: structural drift, *Living Models* Ch 20).

## 4. Which arrows each tier can and cannot speak to

| Arrow(s) | What they claim | Tier 1 (expert incidents) | Tier 2 (vignette) | Tier 3 (field offer, ITT) |
|---|---|---|---|---|
| A01 / B01 `T → U` | The offer leads to use | — | — | **Yes**: uptake vs offer, measured directly |
| A02, A03 `U → S_TAIL, S_EVID` | Help improves content | No (experts don't see who used help) | No | Descriptive mediator only; not identified |
| B02, B03 `U → S_VOL, S_TIME` | Help raises volume and speed | No | No | Descriptive mediator only; not identified |
| A08, A09, B20 content → fit / invitation | Content matters once read | **Candidate** + boundaries | **Yes (stated)**, one factor at a time | No (only bundled in the offer) |
| B08–B13, B17 review gate `P_REV` | Being opened is a binding gate | **Partly**: experts can report whether they opened specific applications; blind to the unseen pool | **No** (vignettes are always "opened") | No (`P_REV` is not observed) |
| B12 `S_TIME → P_REV` | Earlier arrival gets reviewed | Candidate + boundaries | Stated only, via a framed queue | No, unless a separate design randomises timing |
| A05, A06, A07, B04–B07 automated screen | Filters and authorisation gate | **Yes**: the system rules are often known exactly (`reported_policy`) | Not needed | No |
| A10, A11, B18 credentials | Held credentials shift judgments | Candidate | **Yes (stated)** | No |
| A12, B19 `C_PERC` | Screeners respond to inferred traits | Unreliable (introspection limits) | Not varied in this study | No; known from audit literature only |
| B16 `S_VOL → E_LOAD` | Treated students displace others | Experts may describe queue effects | No | **Partly**: only with a cluster or two-level design. Otherwise it biases the ITT and cannot be estimated |
| A17–A19, B21–B26 invite-to-completion | Why invited students don't complete | **Candidate** + boundaries | No | Invited vs completed reported separately; the reasons are not identified |
| FB1, FB2 feedback | Discouragement; employer adaptation | Candidate, with timescale in words | No | FB1: descriptive timing of applications by week. FB2: no |

## 5. Pre-registration notes

Register **before** randomisation, in a public registry (for example the AEA RCT Registry or OSF), with this repository's register version recorded (`methods/paper-2-model-edges.yaml`, version X).

Pre-specify:
1. The estimand: **ITT effect of the offer** on the share completing ≥1 interview in eight weeks, with exact outcome definitions, data sources and the start date of the window.
2. Secondary outcomes (invited ≥1; uptake), and the rule that invited and completed are analysed **separately**.
3. The randomisation unit, strata and any clustering, plus how interference is handled or acknowledged.
4. Mediators as **descriptive** only.
5. Pre-specified subgroups, if any, justified by Tier 1 boundary conditions (for example high- vs low-volume posting fields). These are exploratory, and no individual-level prediction is made.
6. How missing outcomes are handled; whether outcome measurement is blind to arm.
7. **Interpretation table:** this section and §6, fixed in advance, so that results cannot be read as confirming whichever model is convenient.
8. A statement that no expert-elicited quantity enters the analysis.

Tier 1 and Tier 2 are registered separately as qualitative and stated-preference studies. Register versions are frozen at the time of each registration.

## 6. What result would change which model

These are **qualitative** updates to arrow **status** in the register (with a version bump and changelog), not re-estimated strengths.

| Result | Moves toward | Register change |
|---|---|---|
| Tier 1: experts repeatedly report applications that were **never opened** because of queue, calendar or slate-full rules, with boundaries confirmed at member check | Model B | B08–B12, B17 to `supported-by-interview`; A-1 marked disputed |
| Tier 1: experts report that every application passing filters is read, and give contrast pairs that differ only in content | Model A | A08, A09 and B20 (content matters once read) to `supported-by-interview`; B-1 bounded to high-volume settings |
| Tier 2: one-at-a-time content changes shift stated invitations even under a framed long queue | Model A (stated) | A08 / A09 note "supported in stated judgments"; Tier 1 still needed for the real gate |
| Tier 2: content changes stop mattering under a time-pressure frame | Model B (stated) | B11 / B20 note "stated attention to content falls under queue load" |
| Tier 3: ITT increase in **invited** and **completed**, with treated students sending more and earlier applications but no blind-rated change in tailoring | More consistent with B (not proof) | No arrow status changes from the field alone. Record as a "consistent with" note on B02 / B03 / B15 |
| Tier 3: ITT increase, with tailoring improved but volume and timing unchanged | More consistent with A (not proof) | "Consistent with" note on A02 / A08 |
| Tier 3: increase in **invited** but not **completed** | Completion barriers (B22–B26) matter | Prioritise invite-to-completion incidents in the next Tier 1 round |
| Tier 3: null with high uptake, and signs of displacement (control outcomes worse in clusters with many treated students) | B16 interference | B16 status note; redesign randomisation |
| Any tier: experts report employers changing filters in response to AI-written applications | Structural drift (FB2) | Re-elicitation trigger (*Living Models* Ch 17, Ch 20); new register version before further analysis |

## 7. Keeping the models alive (*Living Models* Ch 17 Concept 4, Ch 20)

- The register is the versioned artifact, and every status change carries its evidence and a changelog line.
- Re-elicitation triggers are listed in [`methods/paper-2-evidence-register.md`](paper-2-evidence-register.md).
- Field and vignette results update arrow **status** and **notes** only. *Living Models* Ch 20's Bayesian updating of edge parameters is **out of scope**, because this study does not parameterise arrows.
