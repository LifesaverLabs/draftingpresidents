# Multistage Presidency: Lessig v2.0 Referendum

**Plain-English text of the design, version 0.1.0 (2026-12-06)**

David Clayman, drafted with Claude.

> [!IMPORTANT]
> **Work in progress.** This is a review draft, not a finished proposal and not a legal instrument. It illustrates the range of concerns and the logic the author would like to share. Twelve design questions remain open (Appendix A).

> [!WARNING]
> **No one named here has endorsed this.** People are named in roles, including Lawrence Lessig. They have not all been asked, and nothing here commits them or speaks for them.

## About this document

This is a conversion into English of [`multistage_presidency.pseudo.py`](multistage_presidency.pseudo.py), version 0.1.0. The pseudocode is the source. If the two differ, the difference is an error in this document and should be reported.

How to read it:

| Marking | Meaning |
|---|---|
| **Binding law** | What a court would enforce today. |
| **Ticket pledge** | A voluntary commitment by the candidates. It has no legal force. |
| **Author's note** | A proposal or reason of the author (Clayman). A proposal, not a decision. |
| **Drafter's note** | A comment on how a provision works or where it meets existing law. |
| **[Reserved]** | Something the provision needs that has not yet been defined. |
| **OPEN-n** | One of the twelve open design questions in Appendix A. |
| "Writ ¶n" | A paragraph of the [Writ of Involuntary Candidacy v0.5.4](<Writ of Involuntary Candidacy⁵ v0.5.4.md>). |

The Writ is an older version of this argument and may have drifted from this design. Check each citation against the Writ before relying on it. The Writ's mechanisms have legal force only if a court grants it; until then they are the campaign's own protocol.

"Shall" and "must" are used for the steps the design requires. They state the design. They do not claim legal force unless the article is marked **Binding law**.

## Contents

- [Part I. Preliminary](#part-i-preliminary) (Articles 1 to 5)
- [Part II. Eligibility](#part-ii-eligibility) (Articles 6 to 15)
- [Part III. The charge channel](#part-iii-the-charge-channel) (Article 16)
- [Part IV. The draft](#part-iv-the-draft) (Articles 17 to 22)
- [Part V. The Trinity](#part-v-the-trinity) (Articles 23 to 26)
- [Part VI. The campaign](#part-vi-the-campaign) (Articles 27 to 29)
- [Part VII. The calendar](#part-vii-the-calendar) (Article 30)
- [Part VIII. The three stages](#part-viii-the-three-stages) (Articles 31 to 35)
- [Part IX. Order of operations](#part-ix-order-of-operations) (Article 36)
- [Appendix A. Open design questions](#appendix-a-open-design-questions)
- [Appendix B. Authorities cited](#appendix-b-authorities-cited)
- [Appendix C. Versioning](#appendix-c-versioning)

---

## Part I. Preliminary

### Article 1. Purpose

1. This design is a test case.
2. It models a draft of Lawrence Lessig in order to establish a pattern that can carry a referendum candidacy like his, and the work behind it, into office, and to open the field for others to follow.
3. The draft mechanics serve that aim.
4. The person drafted chooses where to stand. The positions open to that person, and what each does to the case, are set out in Article 4.5 and 4.6.

### Article 2. The three stages

There are three stages and no more.

| Stage | Name | Who | Length |
|---|---|---|---|
| 1 | Fortnighter (catalytic starter) | A person elected President | 1 to 2 weeks |
| 2 | Trinity Presidency | Lessig, ascending from the Vice President slot, with Presidents B and C | Up to 6 months |
| 3 | Snap Election President | The winner of a snap election | The rest of the term |

### Article 3. Term limits

**Binding law** (22nd Amendment, § 1).

1. Only being *elected* President counts toward the two-election limit, unless a person holds the office for more than two years of a term to which someone else was elected.
2. The effect on each role is:

| Role | How the office is reached | Effect |
|---|---|---|
| Fortnighter | Elected President | One of two elections used |
| Lessig, the ascendent | Ascends; serves under two years | Both elections kept |
| Stage 3 successor | Ascends; serves about 3.5 years | One election left |

3. A headgroup Fortnighter with Lessig ascending therefore preserves full two-term capacity for later election years, for brief further Referendums.
4. If Lessig registers directly and is elected President, that uses one of his two elections.

### Article 4. Definitions

**4.1 Dates and periods.**

| Term | Value | Note |
|---|---|---|
| Inauguration | January 20, 2029 | |
| Term End | January 20, 2033 | |
| Confirmation Allowance | 8 weeks | Assumed time for Congress to confirm a Vice President |
| Good Cause Window | 30 days | Writ ¶269(B) |
| Question Period | 1 week | Between a first and a second Sherman statement |

**4.2 Roles.** A person may serve in one of five roles:

- **Fortnighter**: the President during Stage 1.
- **President A**: the official President during Stage 2.
- **Vice President**.
- **Trinity Member**: President B or President C during Stage 2.
- **Successor**: the President during Stage 3.

**4.3 The Command Line** means the Fortnighter, President A, the Vice President and the Successor. These are the Commander-in-Chief, or next in line to be.

**4.4 A Service** means one person's planned time in one role, with a first day and a last day.

**4.5 Stances.** A person who is drafted may take one of six positions. The choice is theirs.

| Stance | Meaning |
|---|---|
| Volunteer | Runs of their own accord |
| Willing Draftee | Accepts the draft and pledges to serve |
| Quiet Cooperator | Neither endorses nor opposes; stays eligible |
| Reluctant | Objects, but would serve if it succeeds |
| Sherman | States: "I will not accept if nominated and will not serve if elected" (Writ ¶195) |
| Silent | Gives no answer |

> **The question to Lessig:** which of these would you take?

**4.6 What each stance does to the test case** (applying Article 19).

| Stance | Effect |
|---|---|
| Volunteer, Willing Draftee, Quiet Cooperator, Reluctant | The case advances at once: he Stands. The least that advances it is Quiet Cooperator: say nothing against it and stay eligible. |
| Silent, or one Sherman statement | The draft stays alive but stalls. It advances only if a court grants the Writ. |
| Two counted Sherman statements, a week or more apart | The draft ends: he is Released. |

A Volunteer stance calls for direct registration as a presidential candidate. Draftee status, and the Quiet Cooperator, Reluctant and Silent stances, and one unsettled Sherman statement, call for the headgroup.

> **Drafter's note.** "Headgroup" is read here as the arrangement in Part VI: a Fortnighter heads the ticket and he is in the Vice President slot.

There are three other ways out, at any stance:

- he shows good cause within 30 days, and is Released;
- someone better or readier is found after a first Sherman statement, and he is Released; or
- he names a Designee, and the case continues with that person in his place.

**4.7 Outcomes.** A draft has one of four outcomes.

| Outcome | Meaning |
|---|---|
| Unresolved | No answer yet, or no mechanism to act on it |
| Stands | Is a candidate, willingly or as a conscript |
| Released | The draft is withdrawn |
| Designee | Names a Lessig Referendum Designee instead |

### Article 5. Kinds of rule

> **Drafter's note.** This article is not in the pseudocode. It gathers into one place the labels the pseudocode puts on each rule.

1. Each rule in Part II is binding law, a ticket pledge, or a condition of the design itself, and is marked.
2. A ticket pledge binds only by the consent of the person who makes it.
3. Where a pledge goes beyond or conflicts with current law, the article says so.

---

## Part II. Eligibility

### Article 6. How the rules apply

1. Every person in the plan has one or more Services (Article 4.4).
2. Each rule in this Part is applied to each Service separately, judged on that person's own dates.
3. A ticket is valid only if every rule permits every Service (Article 29).
4. The same rules apply to the Stage 3 Successor (Article 35).

### Article 7. Constitutional requirements

**Binding law** (Article II; 12th Amendment).

1. This article applies to the Command Line.
2. The person must be a natural-born citizen.
3. The person must be at least 35 years old on the first day of the Service.
4. The person must have been a resident for 14 years.

### Article 8. Consent to candidacy

**Condition of the design.** Neither binding law nor a pledge: it records whether the person is a candidate at all.

1. A person may serve only if that person's draft outcome is **Stands**.
2. That outcome is reached by the draft response (Article 19), by volunteering, or by recruitment with consent.
3. This consent covers candidacy only: access to the ballot.
4. The oath of office is a separate consent. Every stage requires it.

> **Drafter's note.** The Writ does not "require the Respondent to serve if elected" (¶116 E), and it lapses at Electoral College certification (¶269 D). See OPEN-8.

### Article 9. Living donor rule

**Ticket pledge.**

1. Each candidate shall do one of the following:
   1. donate a kidney or a liver lobe;
   2. pledge to do so;
   3. show that they already have;
   4. perform an Equivalent Service; or
   5. state publicly that they are medically or legally disqualified from donating.
2. An **Equivalent Service** is a public-service act of comparable personal risk (the "skydive equivalent").
3. A person who has declined, or whose status is unknown, does not meet this rule.
4. **[Reserved]** What qualifies as an Equivalent Service.

> **Author's note.** Presidents and Vice Presidents oversee a community where about 100,000 people wait for a kidney or liver and many die for lack of living donors. Declining to donate while holding that office is, in the author's word, "chicken". A President who donated would lead by example. The Vice President can be Acting President during surgery and recovery (25th Amendment, § 3).

> **Drafter's note.** The waiting-list figure is from memory and was not checked in this review.

### Article 10. Openness: reasons

> **Author's note.** Loss of privacy is inherent in these roles. Three reasons:
>
> 1. Life history and medical history are to be mined for policy understanding, with scalable, transformative impact.
> 2. Medical history is to be assessed in the open, so that adversaries cannot hold it as a blackmail weapon.
> 3. Every party is free and clear of conflicts of interest, or declares those that remain, and only allowable ones may remain.

Article 13 covers the civil rights part of life history. **[Reserved]** What else "life history" means.

### Article 11. Medical openness

**Ticket pledge** (author's proposal).

1. Radical openness on medical records is a condition of service, at any age.
2. Each person shall publish their full medical record before taking the role.
3. Each person shall keep the record current for the whole of the Service.
4. **The only exception:** material where another identifiable person's privacy is directly at issue. That material is withheld, and nothing else is.
5. As drafted, this article applies to every role.
6. **[Reserved]**
   - which roles beyond the Command Line it should cover;
   - how far back the record goes;
   - who decides that a redaction is justified;
   - how often the record must be updated to be "current".

### Article 12. Financial openness and conflicts of interest

**Ticket pledge**, going beyond current law (author's proposal).

1. Each candidate shall make full financial disclosure before taking a role.
2. Each candidate shall keep that disclosure current for the whole of the Service.
3. The only exception is the one in Article 11.4, and no other.
4. Each candidate shall be cleared of conflicts of interest before taking a role.
5. A conflict may remain only if it is both allowable and publicly declared.
6. Natural family ties and harmless community ties are allowable.

> **Drafter's note.** Existing law already requires a public financial disclosure report from presidential and vice-presidential candidates, but the criminal conflict-of-interest statute (18 U.S.C. § 208) exempts the President and Vice President. Both points are from memory and were not checked in this review. So the clearance step binds as a pledge.

7. **[Reserved]**
   - what "full" covers: tax returns, spouse and family holdings, and how many years back;
   - who does the clearing;
   - what counts as a harmless community tie, and who judges "harmless";
   - whether anything else is allowable;
   - what cures a conflict that is not allowable: divestiture, blind trust or recusal.

### Article 13. Civil rights record

**Ticket pledge.** See OPEN-11.

> **Author's note on naming** (proposed, "for better or worse"). What is now called a criminal record is renamed a **civil rights record**. The natural question on such a record is: "Were you defending or eroding civil rights?"

1. Each candidate shall disclose to the public every civil rights experience in their life, including everything now called criminal, whether or not it was ever charged.
2. Each candidate shall discuss how each one could have been prevented or resolved better.
3. The period covered runs from the age of suffrage to the early debates.
4. After that the duty is ongoing, whenever a serious issue arises that is or should be chargeable in our, or their, model of justice, care and education.

> **Author's note.** It is like a confessional rite, a purge. The reasons:
>
> 1. It removes everything that could be used to blackmail a Presidential.
> 2. Centrally, it is a chance to talk about how things fail and go catastrophically wrong in the lives of people focused on interpersonal excellence and achievement.
> 3. Those who administer justice, care and education must do so without confusing conflicts of interest, hypocrisies, or undeclared experience biases.
> 4. A true but denied and undisclosed charge, raised later against a public unprepared to understand it, either distracts from the rootsolving and prevention work, or comes too late to eliminate a candidate who should have been eliminated.

> [!CAUTION]
> **Cruel trilemma** (flagged by the author). The candidate must either:
>
> 1. disclose, and accept the exposure that follows;
> 2. deny or omit, and be dishonest; or
> 3. stay silent, and fail this rule.
>
> It is a gauntlet Presidentials may need to be able to run. The author leans hard in favour of it. Its design is an open question for the community (OPEN-11).

5. **[Reserved]**
   - whether "experiences" means the candidate's own conduct only, or also what was done to them or what they witnessed;
   - how the privacy exception applies when a disclosure identifies a victim or another participant;
   - what happens to uncharged conduct that can still be prosecuted or sued on, since a public admission can be used as evidence;
   - who judges a disclosure complete, and whether any disclosed conduct bars service or all of it goes to the voters.

### Article 14. Service pledges

**Ticket pledges** (author's proposals).

**14.1 General.**

1. Each person shall sign the pledges that apply to their role before taking it.
2. Eligibility turns only on whether the pledges are signed. Keeping them is conduct in office.
3. In this article, "the Presidents" means the Fortnighter, President A and the Successor.

**14.2 Shared hardship** (all roles).

1. Be willing to go through the difficult or hellish experiences you supervise.
2. The purpose is to understand, in an embodied way, the lives of those under your care, such as people in jail or prison, or people who pick up cigarette litter all their lives, and so to get things done.
3. **[Reserved]** Which experiences, for how long, and who verifies.

**14.3 Litter duty** (all roles).

1. Pick up trash on the street whenever you find it.
2. This is the "Disney step": no one is above city and community cleanliness duty.

**14.4 Step down at 60 percent** (the Presidents).

1. Resign if impeachment charges pass the House with 60 percent or more, so that others, such as the Vice President, can step up.

> **Author's note.** Two-thirds of the Senate to convict is out of reach when the two major parties sit close to 50-50 and can hold their factions loyal (Duverger's law).

> **Drafter's note.** The House impeaches by simple majority (Article I, § 2). So 60 percent is a higher bar than impeachment itself. The pledge replaces the Senate trial.

2. **[Reserved]**
   - whether 60 percent means of members voting or of the whole House;
   - whether the Vice President pledges the same;
   - how the pledge is enforced. A pre-signed resignation held in escrow would do it.

**14.5 Deprotection** (the Presidents).

1. Have no bodyguards, or very few.
2. The purpose is that the President stays sensitive to the risk of the decisions made, and able to hear and meet public outrage.

> **Author's note.** Gathering bodyguards to shield yourself from the public is a step toward unaccountable opinion, and one of the most important steps on the road to dictatorship: it immunises you from the need to keep the affection of the people. A strong Presidency, adept, suited and worth choosing, should not need such security, and certainly not so much of it.
>
> Source: Plato, *Republic* VIII, where the request for a bodyguard marks the would-be tyrant.

> **Drafter's note.** Secret Service protection is statutory (18 U.S.C. § 3056), and the President and Vice President are the ones who may not decline it. This is from memory and was not checked in this review. So the pledge needs a change in the statute, or means "the least the law allows".

3. **[Reserved]**
   - how few is "very few";
   - whether the Vice President and Presidents B and C pledge the same;
   - how this sits with a design that depends on a few named people surviving short, fixed windows.

**14.6 Finger for war** (President A only).

1. "At the arguably necessary extreme" (author): President A is willing to lose a finger for a declaration of war.
2. It would be done by surgery, under anaesthetic, with careful pain management and wound care.
3. It is voluntary, and binding only by President A's own consent.
4. **[Reserved]**
   - the trigger. Congress declares war (Article I, § 8), not the President. Is the trigger signing a declaration, requesting one, or ordering hostilities without one? No war has been declared since 1942;
   - whether any surgeon may ethically remove a healthy finger;
   - whether it applies to the Successor, who holds the same war powers for three and a half years.

### Article 15. Commander-in-Chief age rule

**Ticket pledge today.** The author's position is that it also follows from statute and from the "Anatomic Constitution".

**15.1 The rule.** No one shall serve as Commander-in-Chief, or next in line, past the highest age of mandatory military retirement.

> **Drafter's note.** 10 U.S.C. § 1253: general and flag officers retire at 64. Under subsection (b)(1) the President may defer that for an officer in a three- or four-star position, but not "beyond the first day of the month following the month in which the officer becomes 68 years of age." The statute's text does not reach the President, so today the rule binds as a ticket pledge (Writ ¶¶15-18).

**15.2 The age date.**

1. A person's **retirement date** is the first day of the month after the month of their 68th birthday. A December birthday rolls into January.
2. A person's **latest last day** is the day before the retirement date. The person shall resign on or before it.
3. The retirement date always falls within 68 years and 1 month.
4. Example: Lessig was born June 3, 1961. His retirement date is July 1, 2029, and his latest last day is June 30, 2029. A flat 68 years and 1 month would be July 3.

**15.3 Applying the rule to a Service.** The tests apply in this order.

1. If the role is outside the Command Line, the rule permits the Service.
2. If the Service ends on or before the person's latest last day, the rule permits it.
3. Otherwise the person would serve past the age date. If the role is Vice President, the rule forbids the Service.
4. If the role is Fortnighter, President A or Successor, the rule permits the Service only under the short-service exception in 15.4.

**15.4 Short-service exception** (author's proposal). A President past the age date, whether elected directly or ascending, may serve only if all of the following hold:

1. the person has passed exhaustively thorough medical and cognitive testing **before** taking office;
2. the person is under constant, close medical and neurological and cognitive review for the whole of the Service; and
3. the whole Service is 60 days or less, or up to 90 days if the testing is repeated and freshly reviewed after taking office and before day 60.

**15.5 Absolute limit.** Ninety days is absolute. There is no further extension on any showing.

> **Author's note.** An over-age Commander-in-Chief must never have enough time for a "deception shell" to form around their true capacity.

**15.6 Publication.** The test and review results are published under Article 11.

**15.7 Consequences.**

1. A Successor serving to Term End must be born in January 1965 or later.
2. A Fortnighter past the age date is covered by the same exception: tested before taking office and under constant review throughout, even though the fortnight is far under 60 days.
3. Lessig's Stage 2 service is about 5 months. The exception does not apply to it, even extended, and June 30, 2029 stands.

> **Drafter's note (OPEN-4).** If the 60 days were instead counted from the age date, Lessig could serve to August 29, 2029 (September 28 with the extension) and finish the 6 months himself, with no continuer needed.

**15.8 [Reserved]** Who tests and reviews, and what the tests cover.

---

## Part III. The charge channel

### Article 16. The charge channel

See OPEN-12.

**16.1 The channel.** There shall be a standing public channel where any citizen can bring a charge against a President and see it logically debated, discussed and quantified.

**16.2 Scales.**

1. The scales are algorithmically objective, with thresholds defined in advance.
2. They are internationally uniform, tightening over time to a degree agreed between nations, phased in, with some resignation allowances.
3. Each sovereign suffraged democracy may tighten them further at home, by its own nomic will.

**16.3 Rungs.** A charge can reach the following rungs, in order. Each needs a higher threshold than the one before.

1. Nudge
2. Public warning
3. Formal finding
4. Demand to correct
5. Referral to Congress

**16.4 What is not modelled.**

1. The author's design continues past these rungs to physical force, applied only by one appointed office.
2. Claude declined to draft those rungs, so they are not modelled here.
3. The modelled exits from office are the step-down pledge (Article 14.4) and impeachment.

**16.5 Popular acceptance threshold** (author, leaning in favour).

1. The channel has force only while the population measurably accepts its restraint value.
2. It has force only if that population is adequately cognitively free when asked.
3. If either condition fails, a charge produces no rung: no public mandate, no force.
4. The scale the channel anchors is the ISHS (International Standard Hitler Scale), applied at national level, or at state level.

> **Author's note.** It is a limit we accept on ourselves, and on others who match the same pattern, in the interests of CALM; and it keeps pawns from dying in body for kings who are, in practice, bodily unaccountable.

> **Drafter's note.** The author states this threshold for the office that holds his force rungs. It is applied here to the channel as modelled.

**16.6 Bringing a charge.** The steps apply in this order.

1. Test the two conditions in 16.5. If either fails, stop.
2. Debate and quantify the charge in public, producing a score.
3. The charge reaches the highest rung whose threshold the score meets.

**16.7 Safety claim.**

> **Author's note.** This would likely make Presidents much *safer*. A radicalised citizen who wants a place in history has, today, no channel to carry a charge through. Given one, with the charge debated and scored in public, fewer would act alone. The author believes the assassination attempts on President Trump would not have happened.
>
> His example of the channel at work: growing signal and harmless steps would have given Trump and his party many chances to decide what to do about the prosecutability of January 6th, with fewer stall tactics, with true jury judgment before he stood for or was irreversibly the nominee in the election, and to face his debate opponents.

> **Drafter's note.** The claim is a hypothesis. It is untested, and it rests on the channel being open and credible, not on what the last rung is.

**16.8 [Reserved]**

- how acceptance is measured and what level is enough;
- the test for "adequately cognitively free";
- how often acceptance is re-measured;
- what CALM stands for;
- the ISHS itself;
- who runs the channel and who appoints them;
- the scales and thresholds themselves;
- how a frivolous or abusive charge is screened out;
- what the international agreement is and who joins it.

---

## Part IV. The draft

### Article 17. Draft threshold

See OPEN-10.

1. The question is what shows that a call is strong enough to draft "a candidate of merit".
2. Two measures are proposed:
   1. a citizen panel of 16 cross-signed citizens, which is the Writ's grand-jury size;
   2. 1 percent in a poll that names the person.
3. Neither measure is settled, and neither forum (a court, or a public draft) is chosen.

### Article 18. Newspaper of record

Author's proposal (OPEN-1).

1. A newspaper is a paper of record if:
   1. its circulation is above 25,000; or
   2. it is the regional paper of a smaller city.
2. The Youngstown *Vindicator* is the model for the second test.

> **Drafter's note.** The *Vindicator* printed about 25,000 daily when it closed in 2019, so whether the first test is "above" or "at least" 25,000 matters.

### Article 19. Resolving a response to the draft

**19.1 Inputs.** The outcome depends on the person's stance, the date of the draft, and whether a court has granted the Writ.

**19.2 Order of tests.** The tests apply in this order, and the first that applies decides the outcome.

| Step | If the person... | The outcome is |
|---|---|---|
| 1 | names a Designee (Writ ¶1, ¶266) | Designee |
| 2 | shows good cause within the Good Cause Window | Released |
| 3 | has taken the Sherman stance | as decided under Article 20 |
| 4 | is Silent, and the Good Cause Window has not yet run | Unresolved (keep waiting) |
| 5 | is Silent, and the Good Cause Window has run (Writ ¶269 C) | as decided under Article 21 |
| 6 | has taken any willing stance | Stands |

> **Drafter's note.** The Writ's only exit is good cause: unfitness or incapacity (¶266, ¶269 C). The Sherman rules in Article 20 are the author's model and are not in the Writ.

### Article 20. Sherman statements

**20.1 When a statement counts.** A Sherman statement counts only if:

1. the draft threshold has been reached for that person (Article 17); and
2. at least one paper of record has reported the statement (Article 18).

**20.2 Order of tests.** The tests apply in this order.

1. If the first statement does not count, the outcome is Unresolved.
2. If someone better or readier than the person is found, the outcome is Released. (OPEN-1: who judges this?)
3. The community may question and persuade the person for the Question Period of one week from the first statement.
4. If the person makes a second statement after the Question Period, and it counts, the outcome is Released. This is the double Sherman.
5. Otherwise the outcome is decided under Article 21. One Sherman statement alone does not release.

> **Drafter's note (OPEN-1).** Must the second statement give reasons of principle against the role itself (the conscientious objector standard), or is plain repetition enough? The author: "something in between".

### Article 21. Conscription

1. If a court has granted the Writ, the outcome is Stands.
2. If not, the outcome is Unresolved. Without the Writ, no mechanism exists.

> **Drafter's note (OPEN-8).** A person who Stands under paragraph 1 is a candidate with no oath in view.

### Article 22. Conditions

1. A condition is an answer to the question "what would it take?"
2. One condition is proposed: **debate access**, meaning a guaranteed place in the first Democratic debate.
3. In 2015 Lessig "was excluded from the Democratic debates through rule changes that effectively barred his participation" (Writ ¶61).
4. Debate access is proposed as a good-faith gesture by the DNC. It has not yet been requested of the DNC.
5. The author expects this would remove the risk of a first Sherman statement.
6. It applies only if Lessig registers directly as a presidential candidate in the Democratic lane. Otherwise the Fortnighters debate.

---

## Part V. The Trinity

### Article 23. Composition

1. The Trinity has three members:
   1. **President A**, the official President under existing law; and
   2. **Presidents B and C**.
2. Proposed: Lessig as A; Mary Barra and Atul Gawande as B and C. They have not yet been asked.
3. Until constitutional law formalises the Trinity, the posts for B and C are either:
   1. Special Counsel with the advice and consent of the Senate; or
   2. Special Advisors with the character of President B and C.

> **Drafter's note (OPEN-2).** A Senate-confirmed post must first exist in law (Article II, § 2: offices "which shall be established by Law"). If B is the continuer (Article 26), B's post is the vice presidency, confirmed by both Houses.

### Article 24. Decisions

**24.1 Strict necessity.** Three kinds of question are matters of strict necessity:

1. constitutional reform;
2. organic law; and
3. life at stake with compulsory action. An example is whether the Presidents must carry out federal death sentences themselves.

> **Drafter's note.** lifesaverlabs.us also lists voting rights and suffrage. If that is included, gerrymandering and ranked-choice voting are decided by A alone.

**24.2 How a question is decided.**

1. On a matter of strict necessity, President A decides. B and C cannot override by majority. Each may sit out as a conscientious objector.
2. On every other question, the majority of A, B and C decides.

> **Drafter's note (OPEN-2).** Article II vests the executive power in one President, so majority rule binds A by pledge, not by law.

### Article 25. Shifts and Presidents' Questions

1. The three serve in day, evening and night shifts, with overlaps and handoffs. All three serve together when needed.
2. At Presidents' Questions before Congress, each of A, B and C shall be present unless Congress has released that person.

### Article 26. Filling the Vice President slot in Stage 2

See OPEN-5.

**26.1 The continuer.** The **continuer** is the Trinity member (B or C) who takes over as President A at Lessig's age date and completes the 6 months.

**26.2 The four options.**

| Option | What it means |
|---|---|
| Trinity continuer | B or C is confirmed as Vice President |
| Unfilled | The slot is left empty; the Speaker of the House is next in line |
| VP Trinity | One official Vice President plus two advisers, modelling the office on "community vice" |
| Fortnighter | The Fortnighter cycles down into the slot |

**26.3 Rules common to all options.**

1. Whichever is chosen needs a majority of both Houses (25th Amendment, § 2).
2. It should be announced, with reasons, before the general election.
3. Only the Trinity continuer option lets Gawande or Barra take over at Lessig's age date (OPEN-4). A President is succeeded by the Vice President, and no one else.
4. Under the VP Trinity or Fortnighter option, the sitting Vice President must resign before the Stage 3 Successor can be nominated.

**26.4 The last month** (after Lessig's age date, with the continuer as President A).

1. The author has no proposal yet.
2. The Fortnighter returning as Vice President is the author's "suboptimal" fallback, valued for bracketing the term at both ends.
3. **Constraint.** The snap-election winner becomes President only from the Vice President slot, so the winner must hold it by the end of Stage 2. A different Vice President for that month would need a confirmation of their own, then a resignation, then the winner's confirmation, all inside 26 to 33 days.

> **Proposal (Claude).** The winner is the last-month Vice President, and the Fortnighter backfills Lessig's Trinity seat as an adviser. That needs no confirmation and keeps the bracket.

---

## Part VI. The campaign

### Article 27. Campaign arms

1. A **campaign arm** is one Fortnighter running for President in one lane.
2. The lanes are: Republican, Democratic, Forward, No Labels, Libertarian, Green, Independent.
3. Each Fortnighter pledges to "serve one to two weeks, resign, hand over to the Trinity".
4. An arm exists only by its Fortnighter's own choice. A Fortnighter is therefore a Volunteer and Stands.
5. A Fortnighter who will be past the age date on Inauguration must also pass exhaustively thorough medical and cognitive testing before taking office, and stay under constant review for the fortnight (Article 15.4). Ticket validation enforces it (Article 29).
6. Whether an arm wins its nomination depends on donor counts, polling and debate thresholds.
7. Proposed arms: Clayman (Republican); Courchaine or Siffert (Democratic), if they agree.

### Article 28. Tickets and the general election

1. Each arm is a complete ticket, with its Fortnighter for President and Lessig in the Vice President slot.
2. The handover is therefore the same promise whichever arm wins.
3. Cross-party pairings of two Fortnighters are not the plan. They would leave the Vice President slot without Lessig.
4. Each arm that wins its nomination puts its ticket into the general election.
5. If no arm wins the general election, the plan stops.

> **Drafter's note (OPEN-6).** If two arms are nominated, Lessig is the Vice President nominee on two rival tickets. Electors vote for Vice President on a separate ballot (12th Amendment), so his votes from both arms would be counted together. Party rules (Writ ¶¶248-250) and state ballot laws on this are not yet checked.

### Article 29. Validating a ticket

1. A ticket has one President (the Fortnighter) and exactly one Vice President.
2. Every rule in Part II must permit every Service in the schedule (Article 30).
3. The President and the Vice President must have different home states.
4. In practice, validation is done before the vote.

> **Drafter's note (OPEN-7).** A state's electors cannot vote for a President and a Vice President who are both inhabitants of that state (12th Amendment). Only this pair is tested, not the Trinity. One district court read "inhabitant" as physical presence plus intent to make the state home, when denying an injunction in a case it dismissed for lack of standing: *Jones v. Bush*, 122 F. Supp. 2d 713 (N.D. Tex. 2000).

---

## Part VII. The calendar

### Article 30. The schedule

**30.1 Fixed in advance.** Every date is fixed before the campaign.

**30.2 Common dates.**

| Event | How it is fixed | Date |
|---|---|---|
| Inauguration | Article 4.1 | January 20, 2029 |
| Handover | Inauguration plus 1 to 2 weeks | January 27 to February 3, 2029 |
| Six-month mark | Handover plus 6 months | July 27 to August 3, 2029 |
| Lessig's last day | The earlier of the six-month mark and his latest last day (Article 15.2) | June 30, 2029 |

Lessig is 68 on June 3, 2029, so he serves about 5 months as President A (OPEN-4).

**30.3 Services common to both paths.**

| Person | Role | From | To |
|---|---|---|---|
| Fortnighter | Fortnighter | Inauguration | Handover |
| Lessig | President A | Handover | Lessig's last day |
| B and C | Trinity Member | Handover | End of Stage 2 |

**30.4 Path one: a continuer.** This path applies if Lessig's last day falls before the six-month mark and the Trinity continuer option is chosen (Article 26.2).

1. The continuer must be B or C.
2. Stage 2 ends at the six-month mark.
3. The continuer serves as Vice President from the handover to Lessig's last day, and as President A from the next day to the end of Stage 2.
4. The continuer is nominated at the handover and has until June 30 to be confirmed.
5. The Trinity seat Lessig leaves is backfilled.
6. The Successor is nominated on the day after Lessig's last day: the Vice President slot opens July 1.
7. The snap election must be called 60 days before that: about May 2.

> **Drafter's note.** If the continuer is Mary Barra, born December 24, 1961, her own age date is December 31, 2029. There is no conflict with this window.

> **Drafter's note (OPEN-5).** This path leaves 26 to 33 days to confirm the Successor, against an allowance of 8 weeks.

**30.5 Path two: no continuer.** This path applies in every other case.

1. Stage 2 ends on Lessig's last day. Stage 2 runs 5 months.
2. The Successor is nominated 8 weeks (the Confirmation Allowance) before the end of Stage 2.
3. The snap election must be called 60 days before that: about March 6. That is about 5 weeks after the handover.

> **Drafter's note.** The two Section 2 confirmations so far took about 8 weeks (Ford, 1973) and about 4 months (Rockefeller, 1974).

**30.6 Summary of the two paths.**

| | Path one: continuer | Path two: no continuer |
|---|---|---|
| End of Stage 2 | July 27 to August 3, 2029 | June 30, 2029 |
| Snap election called by | About May 2, 2029 | About March 6, 2029 |
| Successor nominated | July 1, 2029 | 8 weeks before June 30, 2029 |
| Time to confirm the Successor | 26 to 33 days | 8 weeks |

---

## Part VIII. The three stages

### Article 31. Mechanics common to every stage

**31.1 Succession** (25th Amendment, § 1). The legal effect is **binding law**. The resignation that triggers it is pledged conduct.

1. There must be a Vice President in office.
2. The President resigns.
3. The Vice President becomes President.
4. The office of Vice President is then vacant until refilled.

> **Drafter's note.** While the office is vacant, the Speaker of the House is the one who would act as President (3 U.S.C. § 19).

**31.2 Nominating a Vice President** (25th Amendment, § 2). The nomination power is **binding law**. A sitting Vice President's resignation, and the choice of nominee, are pledged conduct.

1. The slot must be vacant first. If there is a sitting Vice President, that person resigns.
2. The President nominates the new Vice President.
3. The nomination is then pending.

**31.3 Confirmation.**

1. A pending nominee takes office when a majority of both Houses has confirmed.
2. A Vice President is "confirmed" for the purposes of this Part when no nomination is pending and the office is filled.

### Article 32. Stage 1: the Opening Move Fortnight

1. Stage 1 lasts 1 to 2 weeks.
2. At its end the Fortnighter resigns and Lessig becomes President under Article 31.1.

### Article 33. The snap election

See OPEN-3.

1. The window from calling the election to its result is 60 days.
2. Proposed: enacting the snap-election statute is the new Congress's first priority. It is to be written so that it can be reused, for recall and for later snap elections.
3. The statute must be law before the date the snap election must be called (Article 30).
4. Its rules must be published before the general election (Writ ¶5).

> **Drafter's note (OPEN-3).** A statute can run the election and certify a winner. The winner takes office only when the President nominates and both Houses confirm (25th Amendment, § 2). Those two acts rest on pledges.

### Article 34. Stage 2: the Trinity Presidency

**34.1 Length and mandate.**

1. The stage is requested to last 6 months. (Version 1.0 said 53 to 60 days.)
2. The reforms are campaign finance, gerrymandering, ranked-choice voting, and others to be listed.

**34.2 On the handover day.**

1. If the chosen option (Article 26.2) names an interim Vice President, President A nominates that person at once. The interim is the continuer, the lead of the VP Trinity, or the Fortnighter, according to the option. Under the Unfilled option there is no nomination.
2. Congress is asked to enact the snap-election statute as its first priority (OPEN-3).

**34.3 Each day until the end of Stage 2.** The stage is driven by the calendar. On each day, in this order:

1. **Confirmation.** Check whether Congress has confirmed any pending Vice President.
2. **Calling the snap election.** On the date the snap election must be called:
   1. if Congress has not enacted the statute, the plan stops (OPEN-3: no statute, no election);
   2. otherwise the snap election is called.
3. **The winner.** When the result is in, the winner is recorded. Standing in the election is consent, so the winner Stands.
4. **The continuer takes over.** On the day after Lessig's last day, if the Trinity continuer option was chosen:
   1. if the continuer is not the confirmed Vice President, the plan stops (OPEN-5: continuer not confirmed in time);
   2. otherwise Lessig resigns, the continuer becomes President A, and Lessig's Trinity seat is backfilled.
5. **Nominating the winner.** From the date the Successor is to be nominated, once there is a winner, and if no nomination is pending and the winner is not already Vice President, President A nominates the winner. An interim Vice President resigns first.
6. **Reforms.** The Trinity takes the next reform not yet passed, decides on it under Article 24, and if it decides in favour and Congress passes it, the reform is recorded as passed.

**34.4 End of the stage.** The stage ends on its scheduled date whether or not every reform has passed. The age rule and the 6-month limit are fixed dates.

### Article 35. Stage 3: the Snap Election President

1. The Successor is the winner of the snap election, nominated during Stage 2.
2. The Successor's Service runs from the end of Stage 2 to Term End.
3. Every rule in Part II must permit that Service. These are the same rules as apply to the ticket.
4. If the Successor has not been confirmed as Vice President, the plan stops.

> **Drafter's note (OPEN-5).** In that case the President stays past the date, or resigns and the Speaker acts.

5. Otherwise the President resigns and the Successor becomes President under Article 31.1. The Successor serves about 3.5 years.

---

## Part IX. Order of operations

### Article 36. The whole sequence

**36.1 The rules.** The eligibility rules are those in Articles 7, 8, 9, 11, 12, 13, 14 and 15.

**36.2 Inputs.** The sequence starts from: Lessig; the campaign arms; the option chosen for the Vice President slot; a continuer, if any; and whether a court has granted the Writ. By default there is no continuer and the Writ has not been granted.

**36.3 Steps.** The steps apply in this order.

1. **Ask.** Lessig is asked: "Will you run? What would it take?" His answer gives his stance and his conditions.
2. **Date.** The draft date is that day, or the day the Writ is served.
3. **Conditions.** The conditions are pursued, for example debate access (Article 22).
4. **Direct registration.** If Lessig is a Volunteer and registers directly, he heads a ticket himself and the order is renegotiated with him (OPEN-9). Clayman, and the equivalent in the other major party, step down. The sequence below does not apply.
5. **Resolve the draft.** Otherwise his outcome is decided under Article 19.
   1. If it is Released or Unresolved, the plan stops. (Unresolved: see OPEN-1 and OPEN-10.)
   2. If it is Designee, the whole sequence starts again with the Designee in his place.
6. **Form the Trinity.** Lessig is A. B and C are recruited with their consent, and Stand only by that consent.
7. **Campaign.** The campaign is run under Part VI. If no arm wins, the plan stops.
8. **Schedule.** The schedule is fixed under Article 30.
9. **Validate.** The ticket is validated under Article 29.
10. **Oath.** If Lessig will not take the oath, the plan stops.

> **Drafter's note (OPEN-8).** This is not a real stop. The Fortnighter is President-elect and pledged to resign.

11. **Inaugurate.** The ticket is inaugurated on Inauguration.
12. **Stages.** Stage 1 (Article 32), Stage 2 (Article 34) and Stage 3 (Article 35) are carried out in that order.

---

## Appendix A. Open design questions

Design patterns suggested by Clayman, 2026-12-05. Not final. Open for deep debate.

| No. | Proposed | Still open |
|---|---|---|
| OPEN-1 | A Sherman statement counts when a newspaper of record reports it. | Who judges "better or readier"; whether the second statement needs reasons of principle. |
| OPEN-2 | The Trinity is the official President A plus Presidents B and C. | Majority rule binds A only by pledge; the posts for B and C. |
| OPEN-3 | Congress creates the snap election by statute, first. | The statute cannot make the nomination or the confirmation. |
| OPEN-4 | Lessig leaves at the age rule; Gawande or Barra completes the 6 months. | This requires that continuer to be Vice President first. |
| OPEN-5 | The Stage 2 presidents choose how to fill the Vice President slot and should say so in advance. | Only one option fits OPEN-4, and it leaves about 4 weeks to confirm the Stage 3 Successor. |
| OPEN-6 | Each arm is a full ticket with Lessig as its Vice President. | Can one person be Vice President nominee on two rival tickets? |
| OPEN-7 | Each Fortnighter must live in a different state from Lessig. | |
| OPEN-8 | | Open only on the conscript path: a Vice President-elect drafted against his will who then declines the oath. Every stage requires the oath. |
| OPEN-9 | Lessig takes the Vice President slot, unless he registers directly. | |
| OPEN-10 | | What threshold justifies a draft, and in which forum. |
| OPEN-11 | | For the community: the design of the civil rights record rule (Article 13), which puts candidates to a cruel trilemma. The author leans hard in favour. |
| OPEN-12 | | The charge channel (Article 16). Its scales, thresholds, operator and last rung are undefined. The author proposes force rungs; they are not modelled here. |

## Appendix B. Authorities cited

"From memory" means the source says the point was not checked in this review.

| Authority | Used in | For |
|---|---|---|
| U.S. Const. art. I, § 2 | 14.4 | The House impeaches by simple majority |
| U.S. Const. art. I, § 8 | 14.6 | Congress declares war |
| U.S. Const. art. II | 7, 24.2 | Presidential qualifications; executive power in one President |
| U.S. Const. art. II, § 2 | 23 | Offices "which shall be established by Law" |
| 12th Amendment | 7, 28, 29 | Separate ballot for Vice President; inhabitants of the same state |
| 22nd Amendment, § 1 | 3 | Two-election limit |
| 25th Amendment, § 1 | 31.1 | Vice President becomes President on resignation |
| 25th Amendment, § 2 | 26.3, 31.2, 33 | Filling a Vice President vacancy |
| 3 U.S.C. § 19 | 31.1 | The Speaker acts as President |
| 10 U.S.C. § 1253 | 15.1 | Mandatory retirement age of general and flag officers |
| 18 U.S.C. § 208 | 12 | Conflict-of-interest statute (from memory) |
| 18 U.S.C. § 3056 | 14.5 | Secret Service protection (from memory) |
| *Jones v. Bush*, 122 F. Supp. 2d 713 (N.D. Tex. 2000) | 29 | Meaning of "inhabitant" |
| Plato, *Republic* VIII | 14.5 | The request for a bodyguard |
| Writ of Involuntary Candidacy v0.5.4 | Throughout | Older version of this argument; may have drifted |

## Appendix C. Versioning

This document carries the version of the pseudocode it converts. Versioning is semantic. Any 0.x version is a draft under review, and anything may change.

| Part | Changes when |
|---|---|
| MAJOR | The three-stage structure changes |
| MINOR | A rule, pledge or mechanism is added or removed |
| PATCH | Wording, corrections or comments are clarified |
