# Who Gets an Interview? Mapping the First Rung

## Assignment and status

Write a substantial rough manuscript for collaborator review, approximately 3,000–4,000 words excluding references. This is a prospective social-science study protocol, not a completed empirical paper. Develop connected scholarly prose, definitions, estimands, design choices and limitations. Do not stop at an outline. Do not invent participants, approvals, funding, effect estimates, descriptive statistics, power results or a successful pilot. Use future or conditional tense for proposed work. Author attribution: Nik Bear Brown. Marrian Mitry is the proposed co-investigator; final authorship and order remain to be agreed.

The source of design authority is `letter/who-gets-an-interview-loi.md` at repository commit d296ac246f484c00a2e3f0486f1ddb3232e8ea4b. A full source snapshot follows below when this input is assembled. Older methods notes supply measurement ideas but their two-arm 3-3-2 experiment is superseded for this draft. Do not call any public source the verified submitted PDF.

## Central question and contribution

Which actionable offers most improve the chance that a consenting early-career job seeker completes an employer interview? Separate the descriptive task of locating losses in the hiring funnel from the experimental task of comparing offers of support. Polished applications, application volume, invitations and completed interviews are different quantities. A study can increase submissions without improving access to interviews. It can increase invitations without increasing completed interviews. Explain why both transitions matter.

The descriptive cohort component will link consenting participants' dated application and outcome records to posting snapshots and occupation context when permitted and reliable. Distinct participant and application denominators must remain visible. Unlinked applications remain part of the person-level interview outcome. A posting dataset is not an applicant-outcome dataset. Coverage of selected boards does not represent the national entry-level labor market. The snapshot counts in the LOI are background claims from existing infrastructure, not findings of this study; omit these numbers from the manuscript unless separately verified.

## Four-arm trial

Proposed population: consenting adult engineering students before active co-op search, initially through Northeastern SEIS Co-op, subject to approvals. Randomize students within cohort and baseline coaching-access strata to:

1. Structured outreach and informational conversations.
2. Role-relevant practice and a portfolio artifact the student can explain and defend.
3. Finding suitable openings and tailoring truthful applications to their requirements.
4. General co-op search planning as the comparison offer.

All arms retain ordinary advising, comparable study contact and the same routine AI search and drafting assistance. No arm forbids students from networking, building a portfolio or applying independently. The contrast concerns an offered program, not exclusive activity or receipt of AI. Define intervention fidelity and cross-arm activity descriptively without restricting the primary analysis to compliant participants. Do not turn this into a factorial design or a direct test of AI versus no AI. Equal contact does not prove equal actual time use.

Primary endpoint: at least one completed employer interview per student within eight weeks across all channels. The exact time origin and the definition of an interview (including recruiter calls and asynchronous interviews) are unresolved operational choices. Propose assignment day as time zero, explicitly subject to protocol approval. Record baseline pipeline invitations separately so pre-existing interview prospects cannot be silently credited to treatment. Record invitations, applications, conversations, referrals, portfolio evidence, offers and placements as secondary outcomes. A task scored without assignment labels can measure relevant skills; it does not by itself identify mediation.

## Measurement and linkage

Use study-generated participant, application, posting, organization and cohort identifiers. Collect event times and observation status separately. Unknown, pending, withdrawn and confirmed non-advancement are distinct states. No employer response in a partial feed is not a confirmed rejection. Record source coverage, date of posting snapshot, duplicates, linkage uncertainty, self-report and corroboration status. Retain required versus preferred skills as separate annotations; do not equate résumé evidence with actual proficiency. Keep identifiers and linkage crosswalks outside this public repository.

Person-level funnel: enrolled, assigned, followed up, any invitation, any completed interview, offer and placement, with separate eligible denominators. Application-level rates are conditional on observed applications and cannot replace the primary intention-to-treat denominator. Use role and employer summaries only with adequate coverage and disclosure review. Coaching access and prior AI use in observational comparisons are not randomized. Selection into applications can induce misleading conditional comparisons.

## Estimands and analysis

Let A_i be randomized offer (0 comparison, 1 outreach, 2 skill evidence, 3 targeting), S_i the randomization stratum and Y_i an indicator for at least one completed interview by the approved eight-week horizon. Primary offer effect: tau_a = E[Y_i(a) - Y_i(0)] for the enrolled study population. This notation assumes a specified allocation environment; competing participants may create interference. Do not imply identification of economy-wide interview creation.

Specify a linear probability model with assignment indicators and stratum fixed effects; use inference consistent with the assignment and prespecified contrast weights. Explain percentage-point effects rather than odds. Prespecify the multiplicity family: three comparisons with control plus three pairwise comparisons among active arms. The LOI calls for simultaneous 95% intervals; the exact procedure must be selected before assignment and must handle correlated contrasts. Ordered point estimates do not establish a unique best intervention. Report rank uncertainty and indistinguishable alternatives. Do not declare no effect from an interval that includes zero.

Prespecify a baseline coaching-access interaction and distinguish it from post hoc subgroup mining. Avoid controlling for application count, portfolio completion or conversations in the primary total-effect regression; these may be post-assignment variables. Descriptive adjustment is a separate analysis. Report follow-up and missingness by arm. For a binary outcome with N assigned, r observed and s observed successes, worst-case risk lies between s/N and (s + N - r)/N. Difference bounds combine the lower risk for one arm with the upper risk for the comparator and vice versa. These are missing-data bounds, not confidence intervals. Do not silently set missing outcomes to zero.

Sample size is not established. Specify a prospective power and feasibility process using pilot baseline risk, attrition, policy-relevant minimum differences, allocation, cohort structure and simultaneous inference. Power for an active-arm difference is essential if ranking is the purpose. Do not import an arbitrary n or claim a powered design. Pool approved cohorts if feasible while recording changes to the offers or market conditions. Analysis-plan freezing and registration precede randomization.

## Interpretation and paper boundary

Paper 1 estimates and ranks offered interventions and describes where applications advance. Paper 2 develops competing screening mechanisms through experts and vignettes. A positive offer effect cannot determine whether a relationship worked through information, referral or confidence, nor whether portfolio work changed skill or signal visibility. Network effects and competition constrain transport and aggregate claims. Results may be null, adverse or too imprecise to rank, all of which should be reportable. Institutional commitments and data access remain conditional.

Draft complete discussion, ethics/data access, reporting plan and limitations sections now. A results-status section must say no participant data or estimates exist and describe the planned tables without invented cells. Proposed figures can be schematic workflow diagrams; no effect-size charts. End with decisions needed before launch, not fabricated conclusions.


---

# Source snapshot: current public LOI

---
geometry: margin=1in
fontsize: 12pt
documentclass: article
linestretch: 1
colorlinks: true
---

![Northeastern University College of Engineering](northeastern-coe-letterhead.png)

# Who Gets an Interview? AI and Access to the First Rung of Work

**Letter of Inquiry | Margaret Olivia Sage Grants | Societal Impacts of Artificial Intelligence**\
**Proposed principal investigator:** Nik Bear Brown, PhD, Northeastern University and Humanitarians AI

## Research question and contribution

**Which actions most improve an early-career job seeker’s chances of getting an interview in the age of AI?** Generative AI makes polished résumés and cover letters quick to produce. We will compare and rank specific candidate actions: building professional relationships, developing and demonstrating role-relevant skills, and targeting applications to suitable openings. The outcome is an employer interview, not how many applications a candidate submits.

## Existing data and tools

Our [Jobs collector](https://github.com/nikbearbrown/ai-jobs/blob/main/data/jobs/2026-11-30/summary.json)[^1] recorded 85,313 open postings across 720 employer boards on November 30, 2026. These are listings from covered boards, not a count of entry-level jobs or a representative sample. The [AI Jobs Map](https://github.com/nikbearbrown/ai-jobs-map)[^2] links postings to organizations and can add context from public records, including H-1B labor-condition filings. The [Reallocation Engine](https://github.com/nikbearbrown/the-reallocation-engine)[^3] brings together posting status, public funding and sponsorship history, and occupation context to help prioritize opportunities. Such records help locate and compare employers; they do not guarantee a vacancy is active, predict sponsorship, or explain why someone was invited.

[A New Shape for Work](https://github.com/nikbearbrown/a-new-shape-for-work)[^4] uses O\*NET task ratings for 911 occupations alongside job-ad requirements and separate AI-use measures. The AI Exposure Explorer, Junior’s Curve, and Irreducibly Human Work Lexicon add occupation context, early-career requirements, and a shared vocabulary for skills and tools. We will use this infrastructure to date-stamp opportunities, identify role-relevant skills and tasks, and guide portfolio work and employer targeting. Our Jobs prototype supports résumé-to-requirement review and planning; the pilot will verify coverage and delivery for the study. Consented application and interview records are the new evidence needed to see who advances.

## Conceptual framework and hypotheses

Search and signaling research finds that advice can broaden search and résumé-writing assistance can improve hiring in online labor markets (Belot et al., 2019; Wiles et al., 2025). On Freelancer.com, employers shifted weight from letter tailoring toward work histories after AI drafting became available (Cui et al., 2026). Experiments on LinkedIn show that the ties people form can affect job mobility (Rajkumar et al., 2022). Neither setting tells us which uses of applicant time improve access to co-op interviews.

The first paper will map where applicants advance or stall and estimate and rank the effects of individual interventions. It will examine employer requirements, baseline skill evidence, application targeting, timing, volume and coaching access, separately tracking invitations and completed interviews. The second paper will examine how the interventions might work by developing formal causal models of employer screening using the [Living Models framework](https://github.com/nikbearbrown/living-models-book)[^5]. We will interview people who make screening decisions, translate their reasoning into competing causal models, and have them check our interpretation. Fictional vignettes can vary the visibility of genuine evidence and arrival order. With approval and enough observations, a later application-level experiment could vary evidence presentation while holding qualifications fixed. Real screening-queue effects require separate evidence.

**Primary question:** Which individual intervention produces the largest increase in completed interviews? We hypothesize that building relationships and producing verifiable evidence of skill can each improve interview access beyond ordinary advising and routine AI support. We will also test targeted application support and estimate whether effects differ by prior access to individualized coaching. No ranking or allocation is assumed.

## Research design and analysis

**Population and assignment.** Subject to Northeastern approval, recruit consenting adult engineering students before active co-op search, initially through Software Engineering and Information Systems (SEIS) Co-op. Randomize within cohort and baseline coaching-access strata. Record prior AI use, experience and intended roles. Participation will not affect ordinary advising or eligibility.

**Individual interventions.** Randomly assign students to one of four groups: (1) structured outreach and informational conversations; (2) role-relevant practice and a portfolio artifact the candidate can explain and defend; (3) identifying openings that fit and tailoring truthful applications to their requirements; or (4) a comparison group receiving general co-op search planning. All groups retain usual advising, receive comparable study contact, and have access to the same routine AI search and drafting assistance. No group is asked to avoid naturally occurring activities. Use Jobs Map to identify employers and Shape of Work to choose relevant tasks. The pilot will check whether each offer changes its intended activity.

**Outcomes and data.** The primary outcome is at least one completed employer interview per student within eight weeks, across all channels. Secondary outcomes include invitations, applications, conversations, referrals, portfolio evidence, offers and placements. A role-relevant task scored without assignment labels helps distinguish skill gains from changes in how skills are presented. Use identical follow-up across groups, corroborate a subset where feasible and consented, and release no identifiable records.

**Analysis.** Estimate intention-to-treat risk differences for each intervention versus the comparison using a linear probability model with assignment indicators and stratum fixed effects. Rank the three interventions by estimated percentage-point gains. Report simultaneous 95% intervals for control and between-intervention contrasts; show which ranks the data cannot distinguish. Prespecify the coaching-access interaction, report follow-up by arm, and bound results under missing outcomes. The estimates describe the effect of offering each intervention, not the effect of every activity participants choose to undertake. Competition for shared vacancies limits claims about total interview creation.

Use pilot interview rates, reach and follow-up to size the trial for meaningful differences between interventions. Pool approved cohorts if needed. If the trial cannot distinguish ranks, report uncertainty rather than declaring a winner.

## Team, timeline and public value

Nik Bear Brown, PhD, would lead intervention design, technical evaluation and reporting. Marrian Mitry, EdD in Higher Education Administration and Northeastern SEIS co-op faculty, has agreed to help lead the study and is the proposed co-investigator. Her research on international-student support would inform recruitment, measurement of advising access and interpretation of barriers. Laura Meyer, SEIS Co-op director, and Jessica Fisher, SEIS associate director and a former recruiter, are proposed SEIS Co-op implementation leads for integrating the study into advising and coordinating employer engagement. Institutional commitments and data access require separate approval. Humanitarians AI would bring the Jobs workflow and early-career workforce experience. We are seeking quantitative labor-market expertise to review power, inference and interpretation before finalizing the protocol.

**First six months:** obtain institutional and human-subjects approvals; verify data coverage; refine the workflow with students and advisors; begin expert elicitation and test follow-up feasibility; finalize the analysis plan. **Year 2:** build the descriptive cohort analysis, test selected mechanisms with vignettes, and run the randomized study across approved cohorts if feasible. **Year 3:** analyze the results, review interpretation with advisors and student representatives, and publish the findings, including null or adverse results, alongside a brief and an implementation checklist. Release the protocol, questionnaires, code and disclosure-reviewed aggregate results; any more detailed data release will depend on consent, privacy review and institutional agreements.

The result will help advisors and applicants prioritize actions using estimated interview gains and the uncertainty around them. More applications alone are not evidence of improved access. Draft measures and data sources are in the [public study repository](https://github.com/nikbearbrown/who-gets-an-interview)[^6].

\newpage

## References

Abbas Nejad, K., Musillo, G., Wicker, T., & Zaccaria, N. (n.d.). [Labor Market Signals: The Role of Large Language Models](https://twicker97.github.io/JM_documents/ChatGPT.pdf)[^7]. Working paper.

Belot, M., Kircher, P., & Muller, P. (2019). [Providing Advice to Jobseekers at Low Cost: An Experimental Study on Online Advice](https://doi.org/10.1093/restud/rdy059)[^8]. *Review of Economic Studies*, 86(4), 1411–1447.

Cui, J., Dias Santamarina, G., & Ye, J. (2026). [Signaling in the Age of AI: Evidence from Cover Letters](https://cowles.yale.edu/research/cfdp-2577-signaling-age-ai-evidence-cover-letters)[^9]. Cowles Foundation Discussion Paper No. 2577.

Northeastern University. (n.d.). [Big Interview/Big Resume](https://careers.northeastern.edu/resources/big-interview-2/)[^10]. Experiential Education and Career Development.

Wiles, E., Munyikwa, Z., & Horton, J. (2025). [Algorithmic Writing Assistance on Jobseekers’ Resumes Increases Hires](https://doi.org/10.1287/mnsc.2024.04528)[^11]. *Management Science*, 71(12), 10144–10164.

Rajkumar, K., Saint-Jacques, G., Bojinov, I., Brynjolfsson, E., & Aral, S. (2022). [A Causal Test of the Strength of Weak Ties](https://doi.org/10.1126/science.abl4476)[^12]. *Science*, 377, 1304–1310.


### Irreducibly Human research papers and repositories

Working manuscripts, protocols and research briefs from the [Irreducibly Human research series](https://www.irreducibly.xyz/research)[^13]; included as background and resources, not as established findings.

- [Reading Work Through Seven Facets](https://github.com/nikbearbrown/reading-work-through-seven-facets)[^14]
- [The Human Share](https://github.com/nikbearbrown/the-human-share)[^15]
- [Irreducibly Human Work Lexicon](https://github.com/nikbearbrown/irreducibly-human-work-lexicon)[^16]
- [A New Shape for Work](https://github.com/nikbearbrown/a-new-shape-for-work)[^17]
- [The Shape of the First Rung](https://github.com/nikbearbrown/the-shape-of-the-first-rung)[^18]
- [The Junior’s Curve: What Employers Ask of Entry-Level STEM Workers](https://github.com/nikbearbrown/the-juniors-curve-employer-demand)[^19]
- [The Junior’s Curve: How Coding Agents Change the Work of First-Year Developers](https://github.com/nikbearbrown/the-juniors-curve-coding-agents)[^20]
- [AI Jobs Map: Organization Hiring Signals](https://github.com/nikbearbrown/ai-jobs-map)[^21] and [AI Jobs Map: Dataset Manuscript](https://github.com/nikbearbrown/ai-jobs-map/blob/paper/dataset-author-review/paper/dataset-manuscript.md)[^22]
- [Frictional: Measuring the Struggle](https://github.com/nikbearbrown/frictional-measuring-the-struggle)[^23]
- [Auditing the Making](https://github.com/nikbearbrown/auditing-the-making)[^24]
- [Process Evidence in Practice](https://github.com/nikbearbrown/process-evidence-in-practice)[^25]
- [Treating AI as a Macroeconomic Shock](https://github.com/nikbearbrown/treating-ai-as-a-macro-shock)[^26]

### Additional study infrastructure

- [Humanitarians AI Jobs: search and skills-gap prototype](https://github.com/nikbearbrown/jobs.humanitarians.ai)[^27]
- [Jobs collector: dated source snapshots](https://github.com/nikbearbrown/ai-jobs)[^28]
- [AI Exposure Explorer: occupation context](https://github.com/nikbearbrown/ai-exposure)[^29]
- [The Reallocation Engine: opportunity prioritization methods](https://github.com/nikbearbrown/the-reallocation-engine)[^30]

[^1]: <https://github.com/nikbearbrown/ai-jobs/blob/main/data/jobs/2026-11-30/summary.json>

[^2]: <https://github.com/nikbearbrown/ai-jobs-map>

[^3]: <https://github.com/nikbearbrown/the-reallocation-engine>

[^4]: <https://github.com/nikbearbrown/a-new-shape-for-work>

[^5]: <https://github.com/nikbearbrown/living-models-book>

[^6]: <https://github.com/nikbearbrown/who-gets-an-interview>

[^7]: <https://twicker97.github.io/JM_documents/ChatGPT.pdf>

[^8]: <https://doi.org/10.1093/restud/rdy059>

[^9]: <https://cowles.yale.edu/research/cfdp-2577-signaling-age-ai-evidence-cover-letters>

[^10]: <https://careers.northeastern.edu/resources/big-interview-2/>

[^11]: <https://doi.org/10.1287/mnsc.2024.04528>

[^12]: <https://doi.org/10.1126/science.abl4476>

[^13]: <https://www.irreducibly.xyz/research>

[^14]: <https://github.com/nikbearbrown/reading-work-through-seven-facets>

[^15]: <https://github.com/nikbearbrown/the-human-share>

[^16]: <https://github.com/nikbearbrown/irreducibly-human-work-lexicon>

[^17]: <https://github.com/nikbearbrown/a-new-shape-for-work>

[^18]: <https://github.com/nikbearbrown/the-shape-of-the-first-rung>

[^19]: <https://github.com/nikbearbrown/the-juniors-curve-employer-demand>

[^20]: <https://github.com/nikbearbrown/the-juniors-curve-coding-agents>

[^21]: <https://github.com/nikbearbrown/ai-jobs-map>

[^22]: <https://github.com/nikbearbrown/ai-jobs-map/blob/paper/dataset-author-review/paper/dataset-manuscript.md>

[^23]: <https://github.com/nikbearbrown/frictional-measuring-the-struggle>

[^24]: <https://github.com/nikbearbrown/auditing-the-making>

[^25]: <https://github.com/nikbearbrown/process-evidence-in-practice>

[^26]: <https://github.com/nikbearbrown/treating-ai-as-a-macro-shock>

[^27]: <https://github.com/nikbearbrown/jobs.humanitarians.ai>

[^28]: <https://github.com/nikbearbrown/ai-jobs>

[^29]: <https://github.com/nikbearbrown/ai-exposure>

[^30]: <https://github.com/nikbearbrown/the-reallocation-engine>
