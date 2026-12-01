# Claims to test: the 3-3-2 split

**Status:** draft, 2026-12-01. Not reviewed by the study leads. Every line here is a **hypothesis, not a finding**.

## Summary

The essay "The 3-3-2 Split: Why Your Job Search is Probably Backwards" proposes spending three parts of job-search time on networking, three on building credibility, and two on researching and applying. Its three parts match the three interventions in the Letter of Inquiry's four-group field study ([validation-plan.md](validation-plan.md), section 3): relationships, skill and evidence, and targeted applications. The field study can therefore test the framework's parts directly.

This file registers the essay's causal claims as hypotheses. For each it gives the claim, the source the essay relied on, how well that source holds up, and which part of the study could test it.

Two things stand out:

- **The essay links to no sources.** As read on 2026-12-01, it names one source in the text, the Bureau of Labor Statistics "and multiple career platforms," without a link or a named study. Every other figure is given without a source.
- **Three of its best-known claims do not hold up as stated:** the share of applications rejected by software, the share of jobs filled through networking, and the claim that more applications lower success.

None of the essay's numbers is entered anywhere else in this folder: not in the register, the diagrams, or the coding template.

## The essay

| | |
|---|---|
| Title | "The 3-3-2 Split: Why Your Job Search is Probably Backwards" |
| Author | Nik Bear Brown |
| Date | The study lead's review gives February 2, 2026. The page showed February 3, 2026 when read. |
| Address | https://www.nikbearbrown.com/blog/the-3-3-2-split-why-your-job-search |

`main` already treats the split as "a testable starting point, not an optimized recipe" (`methods/3-3-2-interventions.md`).

## Verification status words

| Status | Meaning |
|---|---|
| `unsourced` | The essay gives a figure or claim with no source. Nothing was found to check it against. |
| `unsupported` | The figure was traced, and its origin does not support it. |
| `confounded` | A pattern may exist, but the essay's causal reading is not justified by it. |
| `plausible_untested` | Reasonable, widely believed, and not tested in a setting like this study's. |

No claim below has the status "supported."

## The six claims the study lead named

| # | Claim, in one line | Source the essay relied on | Verification status | Which part of the study could test it |
|---|---|---|---|---|
| 1 | Networking produces more interviews than cold applying. | None given. The essay states that referrals convert to interviews at a far higher rate than cold applications, and that referred candidates are several times more likely to be hired. | `confounded`. People who get referrals differ from people who do not, in experience, connections, and the roles they pursue. A higher rate among referred applicants does not show that networking would produce the same for someone else. | Four-group study, group 1 (relationships) against the comparison group: completed interviews within eight weeks, with referrals recorded. Edges F48, F26, F36. It tests the offer of support, not networking itself. |
| 2 | Portfolio and credibility work raise invitation rates. | None given. The essay's support is about pay: figures for a wage premium for AI skills and for practical skills over certificates. None is about invitations. | `plausible_untested`. The pay figures are `unsourced` and, even if right, are not evidence about being invited to interview. | Four-group study, group 2 (skill and evidence) against the comparison group. Edges F41, F42, then F43. The blind-scored task helps separate a gain in skill from better evidence of it. Eight weeks may be too short to see it; see validation plan, section 3.7. |
| 3 | Tailored applications outperform volume. | None given. The essay states response rates for tailored applications against mass applications, and a share of hiring managers who reject generic cover letters. | `unsourced`, and `confounded` as a comparison: people who tailor differ from people who mass-apply, and they apply to different postings. | Four-group study, group 3 (targeted applications) against the comparison group. That group is offered fit and tailoring together, so the study cannot separate them. Edges F08, F20, F45, F47. Vignette, forced-read condition, for tailoring alone. The later application-level experiment, if it runs, for tailoring with real stakes. None of these tests volume. |
| 4 | Applying past a certain volume lowers success. | "The Bureau of Labor Statistics and multiple career platforms," with no link and no named study. The essay gives offer rates for people with a moderate number of applications and for people with many. | **`confounded` by reverse causation.** People who are struggling send more applications. A lower success rate among high-volume applicants is what one would see even if each extra application helped. The pattern cannot show that sending more causes less success. | No group varies volume. It would need a group supported to send more applications and nothing else. Edge F16. The study records applications as a secondary outcome, so it can describe volume and interviews together, and that description must not be read as an effect. |
| 5 | Most applications are rejected by an ATS before a human sees them. | None given. The essay states that about three quarters of applications never reach a human. | **`unsupported`.** The 75% figure traces to Preptel, a résumé-services company, and reached wide circulation through articles that cited no research. The study lead's review dates the origin to a 2012 sales pitch. Two published accounts trace the figure to Preptel, find no underlying data, and report that the company went out of business in 2013. A 2026 report of recruiter interviews says software rarely rejects on content, that knockout questions on absolute requirements are the common automated filter, and that the larger problem is volume, with later applications often not read by a person. | Interviews: the reading-mode questions and "was there a point where the application could have stopped without anyone reading it?" Edges F09, F34. A technical test of parsing software for F34. Field: the descriptive queue measurement, where timestamps are stored. Note that the correction points toward Model B: applications go unread because of volume and timing, not because software rejects them. |
| 6 | Most jobs are filled through networking. | None given. The essay states a "hidden job market" in which a large majority of positions are never advertised, and gives several different shares in different places. | **`unsupported` as a population figure.** The 85% figure comes from a 2016 article on LinkedIn based on a public, self-selected survey: anyone could answer, and the sample was not random or representative. No large study confirms a figure near it. | Not testable as a population figure by this study, which follows one program's participants. The four-group study can report, for participants, what share of interviews came with a referral. That is a description of this group, not a figure for the labor market. |

## Sources for the corrections in rows 5 and 6

These are public web pages. They were read on 2026-12-01 to check what the study lead's review reported. They are commentary and trade reporting, not research, and are listed as candidates for the study leads to approve or replace.

| Used for | Source | What it says | Caution |
|---|---|---|---|
| Row 5 | Christine Assaf, "Your job application was rejected by a human, not a computer," HR Tact, October 5, 2020. https://hrtact.com/2020/10/05/your-job-application-was-rejected-by-a-human-not-a-computer/ | Traces the 75% figure back through news and career sites to Preptel; finds no source data; reports Preptel went out of business in August 2013 | Mentions a 2012 article about Preptel but does not itself state the year the figure originated. The 2012 date is from the study lead's review |
| Row 5 | Pat Brothwell, HiringThing blog (the address in the review redirects to https://www.hiringthing.com/blog/applicant-tracking-system-myths) | Attributes the figure to Preptel, calls the company defunct, and relies on Assaf's account | Written by a company that sells applicant tracking software |
| Row 5 | Ron Kness, "Recruiters Reveal ATS Doesn't Kill Your Resume – It's Overwhelming Volume," ClearanceJobs, July 29, 2026. https://news.clearancejobs.com/2026/07/29/recruiters-reveal-ats-doesnt-kill-your-resume-its-overwhelming-volume/ | Reports interviews with U.S. recruiters conducted by a résumé-tool company | No sample size is given. It is a report of recruiter interviews by a company with a product to sell. A hypothesis, not evidence of an effect |
| Row 6 | Andrew Fennell, "Networking statistics," StandOut CV, updated August 11, 2025. https://standout-cv.com/?p=43741 | Says the 85% figure came from a 2016 article on LinkedIn based on a public, non-scientific survey | Does not name who ran the survey. Credits the analysis to another author's article, which was not read |

## Other causal claims in the essay

Registered so they are not lost. All are `unsourced` in the essay.

| # | Claim, in one line | Status | Which part of the study could test it |
|---|---|---|---|
| 7 | A large share of postings are "ghost jobs" that will never be filled. | `unsourced` | Not tested by this study. The queue measurement touches a neighboring question: applications that arrived after selections were made. |
| 8 | A résumé needs to match a set share of a posting's keywords to be read. | `unsourced`; inherits the problem in row 5 | Technical test of parsing software (F34). Interviews with process owners. |
| 9 | Referred hires are made faster and stay longer. | `unsourced` | Outside this study, which ends at the interview. |
| 10 | Alumni respond to outreach at a high rate. | `unsourced` | Group 1 could record replies descriptively. |
| 11 | Validated AI skills and practical skills carry a wage premium, larger than for certificates or a master's degree. | `unsourced` | Outside this study, which does not measure pay. |
| 12 | Hiring managers now interview on reasoning and decision-making. | `unsourced` | Interviews with reviewers can report whether they do. |
| 13 | Public work (a portfolio, a code repository, writing) makes an applicant discoverable. | `plausible_untested` | Group 2; the channel through which each interview came. |
| 14 | Mass applying leads to burnout and harms mental health. | `unsourced` | Outside this study as designed. |
| 15 | The 3-3-2 allocation as a whole produces more interviews, faster hires, higher pay, and longer retention than applying all day. | `plausible_untested`. The essay presents this as settled; no source is given | The Letter of Inquiry tests the three parts separately, each against a comparison group, and does not test the allocation as a package. `main`'s methods files still describe a package comparison. Neither tests pay or retention. |

The essay also gives different figures in different places for the same idea (for example the share of hiring through networking). Whichever is meant, none is sourced.

## How these enter the register

- A claim becomes an evidence row only when a study result bears on it. No row has been added.
- The edges the claims bear on already exist (F16, F20, F26, F34, F36, F41 to F48). No status has changed.
- If a claim is tested, the result is recorded as direction and scope against the edge, under the rules in [evidence-register.md](evidence-register.md). The essay's own figures are never used as a baseline, a target, or a planning assumption.

## A note for the study lead

The review suggests the essay may be worth a correction note. Rows 4, 5 and 6 are the ones a note would need to cover. Nothing has been changed on the essay or on `main`.
