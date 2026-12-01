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
