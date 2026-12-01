---
geometry: margin=1in
fontsize: 12pt
documentclass: article
linestretch: 1
colorlinks: true
---

# Who Gets an Interview? AI and Access to the First Rung of Work

**Letter of Inquiry | Margaret Olivia Sage Grants | Societal Impacts of Artificial Intelligence**\
**Proposed principal investigator:** Nik Bear Brown, PhD, Northeastern University and Humanitarians AI

## Research question and contribution

When AI can search job boards and draft polished application materials, what should applicants do with the time they save? This study asks whether early-career job seekers get more interviews by spending that time building relationships and developing skills they can demonstrate, rather than sending more applications.

## Existing data and tools

Our [Jobs collector](https://github.com/nikbearbrown/ai-jobs/blob/main/data/jobs/2026-11-30/summary.json) recorded 85,313 open postings across 720 employer boards on November 30, 2026. These are listings from covered boards, not a count of entry-level jobs or a representative sample. The [AI Jobs Map](https://github.com/nikbearbrown/ai-jobs-map) links postings to organizations and can add context from public records, including H-1B labor-condition filings. The [Reallocation Engine](https://github.com/nikbearbrown/the-reallocation-engine) brings together posting status, public funding and sponsorship history, and occupation context to help prioritize opportunities. Such records help locate and compare employers; they do not guarantee a vacancy is active, predict sponsorship, or explain why someone was invited.

[A New Shape for Work](https://github.com/nikbearbrown/a-new-shape-for-work) uses O*NET task ratings for 911 occupations alongside job-ad requirements and separate AI-use measures. The AI Exposure Explorer, Junior’s Curve, and Irreducibly Human Work Lexicon add occupation context, early-career requirements, and a shared vocabulary for skills and tools. We will use this infrastructure to date-stamp opportunities, identify role-relevant skills and tasks, and guide portfolio work and employer targeting. Our Jobs prototype supports résumé-to-requirement review and planning; the pilot will verify coverage and delivery for the study. Consented application and interview records are the new evidence needed to see who advances.

## Conceptual framework and hypotheses

Search and signaling research finds that advice can broaden search and résumé-writing assistance can improve hiring in online labor markets (Belot et al., 2019; Wiles et al., 2025). On Freelancer.com, employers shifted weight from letter tailoring toward work histories after AI drafting became available (Cui et al., 2026). Experiments on LinkedIn show that the ties people form can affect job mobility (Rajkumar et al., 2022). Neither setting tells us which uses of applicant time improve access to co-op interviews.

The first paper will connect those sources to map where applicants advance or stall. It will examine employer requirements, baseline skill evidence, application targeting, timing, volume and coaching access, separately tracking invitations and completed interviews. The second paper will develop formal causal models of employer screening using the [Living Models framework](https://github.com/nikbearbrown/living-models-book). We will interview people who make screening decisions, translate their reasoning into competing causal models, and have them check our interpretation. Fictional vignettes can vary the visibility of genuine evidence and arrival order. With approval and enough observations, a later application-level experiment could vary evidence presentation while holding qualifications fixed. Real screening-queue effects require separate evidence.

**H1:** With equal time and access to AI, a 3-3-2 plan will lead to more completed interviews than application-focused support. **H2:** The effect will be larger for students with less prior access to individualized coaching. The proposed allocation is a hypothesis, not an established optimum.

## Research design and analysis

**Population and assignment.** Subject to Northeastern approval, recruit consenting adult engineering students before their active co-op search, initially through Software Engineering and Information Systems (SEIS) Co-op. Randomize students 1:1 within cohort and baseline coaching-access strata. Measure prior AI use, experience and intended roles before assignment. Participation has no bearing on ordinary advising or eligibility.

**Intervention and comparison.** Both groups retain usual co-op advising and get equal study support time and the same AI help finding openings and drafting truthful materials. The 3-3-2 group is encouraged to spend three parts of its available search time networking, three building credibility through demonstrable skills and portfolio work, and two researching and applying to suitable openings. Candidates conduct real conversations, practice skills, produce and defend their own work, and verify and submit their applications. Jobs Map helps target employers and Shape of Work helps choose relevant tasks. The comparison group gets application-focused planning without quotas or instructions to forgo networking or portfolio work. The pilot checks whether the offer changes time use.

**Outcomes and data.** The primary outcome is at least one completed employer interview per student within eight weeks, across all channels. Secondary outcomes include invitations per student, applications, time by activity, informational conversations and referrals, new portfolio evidence, and offers and placements. A short role-relevant task scored without assignment labels distinguishes skill gains from presenting existing skills more clearly. Both groups receive identical follow-up. Corroborate a subset where feasible and consented; report posting coverage gaps. No identifiable records will be released.

**Analysis.** Estimate the intention-to-treat risk difference using a linear probability model with assignment and stratum fixed effects; report 95% intervals and test a prespecified assignment-by-coaching interaction. Report follow-up by arm, keep missing outcomes distinct from zero, and show sensitivity bounds. Compare application counts and skill outcomes separately. The head-to-head test does not isolate the causal effect of any one component. Competition for shared vacancies also limits claims about growth in total interviews.

The feasibility stage will estimate reachable cohort size, baseline interview rates and follow-up completion, and identify a minimum meaningful effect before setting sample size. If one cycle is too small, pool additional approved cycles or limit the study to feasibility. We do not assume power for small subgroup differences.

## Team, timeline and public value

Nik Bear Brown, PhD, would lead intervention design, technical evaluation and reporting. Marrian Mitry, EdD in Higher Education Administration and Northeastern SEIS co-op faculty, has agreed to help lead the study and is the proposed co-investigator. Her research on international-student support would inform recruitment, measurement of advising access and interpretation of barriers. Laura Meyer, SEIS Co-op director, and Jessica Fisher, SEIS associate director and a former recruiter, are proposed SEIS Co-op implementation leads for integrating the study into advising and coordinating employer engagement. Institutional commitments and data access require separate approval. Humanitarians AI would bring the Jobs workflow and early-career workforce experience. We are seeking quantitative labor-market expertise to review power, inference and interpretation before finalizing the protocol.

**First six months:** obtain institutional and human-subjects approvals; verify data coverage; refine the workflow with students and advisors; begin expert elicitation and test follow-up feasibility; finalize the analysis plan. **Year 2:** build the descriptive cohort analysis, test selected mechanisms with vignettes, and run the randomized study across approved cohorts if feasible. **Year 3:** analyze the results, review interpretation with advisors and student representatives, and publish the findings, including null or adverse results, alongside a brief and an implementation checklist. Release the protocol, questionnaires, code and disclosure-reviewed aggregate results; any more detailed data release will depend on consent, privacy review and institutional agreements.

The result will help advisors decide how to allocate advising time and help applicants choose a strategy. More applications alone are not evidence of improved access. Draft measures and data sources are in the [public study repository](https://github.com/nikbearbrown/who-gets-an-interview).

\newpage

## References

Abbas Nejad, K., Musillo, G., Wicker, T., & Zaccaria, N. (n.d.). [Labor Market Signals: The Role of Large Language Models](https://twicker97.github.io/JM_documents/ChatGPT.pdf). Working paper.

Belot, M., Kircher, P., & Muller, P. (2019). [Providing Advice to Jobseekers at Low Cost: An Experimental Study on Online Advice](https://doi.org/10.1093/restud/rdy059). *Review of Economic Studies*, 86(4), 1411–1447.

Cui, J., Dias Santamarina, G., & Ye, J. (2026). [Signaling in the Age of AI: Evidence from Cover Letters](https://cowles.yale.edu/research/cfdp-2577-signaling-age-ai-evidence-cover-letters). Cowles Foundation Discussion Paper No. 2577.

Northeastern University. (n.d.). [Big Interview/Big Resume](https://careers.northeastern.edu/resources/big-interview-2/). Experiential Education and Career Development.

Wiles, E., Munyikwa, Z., & Horton, J. (2025). [Algorithmic Writing Assistance on Jobseekers’ Resumes Increases Hires](https://doi.org/10.1287/mnsc.2024.04528). *Management Science*, 71(12), 10144–10164.



Rajkumar, K., Saint-Jacques, G., Bojinov, I., Brynjolfsson, E., & Aral, S. (2022). [A Causal Test of the Strength of Weak Ties](https://doi.org/10.1126/science.abl4476). *Science*, 377, 1304–1310.

Brown, N. B. (2026). [The 3-3-2 Split: Why Your Job Search Is Probably Backwards](https://www.nikbearbrown.com/blog/the-3-3-2-split-why-your-job-search). Source of the proposed allocation.

### Irreducibly Human research papers and repositories

Working manuscripts, protocols and research briefs from the [Irreducibly Human research series](https://www.irreducibly.xyz/research); included as background and resources, not as established findings.

- [Reading Work Through Seven Facets](https://github.com/nikbearbrown/reading-work-through-seven-facets)
- [The Human Share](https://github.com/nikbearbrown/the-human-share)
- [Irreducibly Human Work Lexicon](https://github.com/nikbearbrown/irreducibly-human-work-lexicon)
- [A New Shape for Work](https://github.com/nikbearbrown/a-new-shape-for-work)
- [The Shape of the First Rung](https://github.com/nikbearbrown/the-shape-of-the-first-rung)
- [The Junior’s Curve: What Employers Ask of Entry-Level STEM Workers](https://github.com/nikbearbrown/the-juniors-curve-employer-demand)
- [The Junior’s Curve: How Coding Agents Change the Work of First-Year Developers](https://github.com/nikbearbrown/the-juniors-curve-coding-agents)
- [AI Jobs Map: Organization Hiring Signals](https://github.com/nikbearbrown/ai-jobs-map) and [AI Jobs Map: Dataset Manuscript](https://github.com/nikbearbrown/ai-jobs-map/blob/paper/dataset-author-review/paper/dataset-manuscript.md)
- [Frictional: Measuring the Struggle](https://github.com/nikbearbrown/frictional-measuring-the-struggle)
- [Auditing the Making](https://github.com/nikbearbrown/auditing-the-making)
- [Process Evidence in Practice](https://github.com/nikbearbrown/process-evidence-in-practice)
- [Treating AI as a Macroeconomic Shock](https://github.com/nikbearbrown/treating-ai-as-a-macro-shock)


### Additional study infrastructure

- [Humanitarians AI Jobs: search and skills-gap prototype](https://github.com/nikbearbrown/jobs.humanitarians.ai)
- [Jobs collector: dated source snapshots](https://github.com/nikbearbrown/ai-jobs)
- [AI Exposure Explorer: occupation context](https://github.com/nikbearbrown/ai-exposure)
- [The Reallocation Engine: opportunity prioritization methods](https://github.com/nikbearbrown/the-reallocation-engine)
