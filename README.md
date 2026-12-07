# Drafting Presidents

A design, written as pseudocode, for a three-stage presidency that could carry a single-issue reform referendum into office. The worked example is a draft of Lawrence Lessig for the 2028 election.

**Status: work in progress, version 0.1.0.** This is not a finished proposal. It is shared for review and debate.

**No one named here has endorsed this.** The design names real people in roles, including Lawrence Lessig. They have not all been asked, and nothing in this repository commits them or speaks for them.

## The idea

A reform candidate who wants to fix the system and then leave has no natural path through a four-year presidency. This design splits one presidential term into three stages:

| Stage | Who | How long | What happens |
|---|---|---|---|
| 1. Fortnighter | A "catalytic starter" elected President | 1 to 2 weeks | Takes the oath, then resigns so the Vice President ascends |
| 2. Trinity Presidency | The reform candidate, ascending from the Vice President slot, working with two co-presidents from the major parties | Up to 6 months | Carries out the reform mandate |
| 3. Snap Election President | The winner of a snap election | The rest of the term | Governs normally |

Because the reform candidate ascends and serves under two years, the 22nd Amendment's two-election limit is untouched for that person.

The design is a test case. Its aim is to establish a pattern that other referendum candidacies could follow.

## Why several Fortnighters

The design works best with **at least three Fortnighter candidates**, each running for President in a different party's lane:

| Arm | Lane |
|---|---|
| 1 | Republican |
| 2 | Democratic |
| 3 | Forward Party |
| More | Ideally other parties as well |

All of them share one goal: to pass the torch to Lessig and a Dream Team.

- **Why not one Fortnighter for all three?** The existing partisan party system does not allow one person to cross-register as the candidate of all three parties. So each lane needs its own Fortnighter.
- **Why it does not matter who wins.** Every arm makes the same pledge. Whichever party wins a plurality, after a fortnight the Lessig Referendum, or Dream Team, commences.
- **What follows.** A snap election then decides who holds office for the rest of the term.

Whether one person can be the Vice President nominee on several rival tickets at once is an open question (OPEN-6 in the design).

## Why the conditions of service are demanding

The author's view, in his words, is that **we should stop electing chickens into office.**

- **The power is lethal.** These officers make life-and-death decisions that regularly extend into violence, war and pivotal questions of public health.
- **It can spiral.** Those decisions can quickly get out of control and kill thousands, tens of thousands or hundreds of thousands of people.
- **So the scrutiny should match.** Anyone who seeks that power should be able to withstand scrutiny as serious as the power itself, in person and in public, including free and open academic study of their decisions.

The design applies this through voluntary pledges: open medical and financial records, disclosure of a full civil rights record (the author's name for what is now called a criminal record), few or no bodyguards, a pledge to step down if 60 percent of the House votes to impeach, and a public charge channel where any citizen can bring a charge against a President and see it debated and scored.

### The same argument applies to organ donation

The author applies the "chicken" argument to living organ donation as well. This is his view:

- **The need.** Presidents and Vice Presidents oversee a community in which about 100,000 people are waiting for a kidney or liver, and many die, almost entirely needlessly, because too few living donors step forward.
- **The example not set.** A President who donated would show, by leadership example, how much living donation matters. The author's figure is that one donor could save up to 6 other Americans.
- **The current President.** In the author's view, the current President has never served in danger for the public in his life, could make this commitment, and has not. On that view, each day in office without it is a choice to let more Americans die.
- **It is practical.** The Vice President, JD Vance, could serve as Acting President during the surgery and a short recovery, under Section 3 of the 25th Amendment.

Three cautions from the drafter:

- **The numbers are unverified.** The waiting-list figure is from memory. A living donor gives one kidney or part of a liver; the "up to 6" figure may rest on donation chains, and its basis is not stated.
- **Age.** A donor of the current President's age would very likely be medically ruled out. The design's donor rule already allows for that: a candidate may state publicly that they are medically disqualified.
- **It is a pledge.** No law requires any officeholder to donate.

The author goes further and proposes that a President should also answer to a single appointed office with authority to use physical force. That part is not modelled in this repository.

## What is in this repository

All files are in [`draftingprecedents/`](draftingprecedents/).

| File | What it is |
|---|---|
| [`multistage_presidency.md`](draftingprecedents/multistage_presidency.md) | The design in plain English, as numbered articles. **Start here** if you prefer prose. |
| [`multistage_presidency.pseudo.py`](draftingprecedents/multistage_presidency.pseudo.py) | The design as Python-flavoured pseudocode, about 850 lines. This is the source; the English text is converted from it. |
| [`Writ of Involuntary Candidacy⁵ v0.5.4.md`](<draftingprecedents/Writ of Involuntary Candidacy⁵ v0.5.4.md>) | An earlier legal draft of the same argument, converted to Markdown |
| [`Writ of Involuntary Candidacy⁵ v0.5.4.docx`](<draftingprecedents/Writ of Involuntary Candidacy⁵ v0.5.4.docx>) | The original Word file of the Writ |
| [`LICENSE`](draftingprecedents/LICENSE) | CC0 1.0 Universal |

The Writ is older than the pseudocode and may have drifted from it. Where the pseudocode cites "Writ ¶n", check the citation against the Writ before relying on it.

## How to read the pseudocode

The file is **not runnable**. It uses Python's shape because classes, conditions and ordered steps state a design more exactly than prose does. Your editor will report syntax errors; that is expected.

It reads top to bottom in this order:

1. **Header**: purpose, the three stages, term limits, versioning.
2. **Stances and outcomes**: the positions a drafted person can take, from volunteer to a "Sherman statement" refusal, and what each does to the draft.
3. **Eligibility rules**: who may serve in which role.
4. **The charge channel**: a public channel for bringing and scoring charges against a President.
5. **The draft**: what threshold justifies a draft, and how a response or refusal is resolved.
6. **The Trinity**: how three people share one presidency under existing law.
7. **The campaign and the calendar**: tickets, validation, and every date fixed in advance.
8. **Stages 1 to 3** and the orchestrator that runs them in order.
9. **Design questions**: twelve open questions, listed at the bottom as OPEN-1 to OPEN-12.

### Law versus pledge

Each rule is labelled as one of two things, and the difference matters:

- **Binding law**: what a court would enforce today, such as the Constitution's age, citizenship and residency requirements.
- **Ticket pledge**: a commitment the candidates make voluntarily. These have no legal force.

Most of the rules are pledges. They include an age limit for the Commander-in-Chief drawn from military retirement law, living organ donation or an equivalent, open medical and financial records, disclosure of a full civil rights record, and several conduct pledges in office.

### Whose view is it

Comments marked "Clayman" record the author's proposals and reasons. They are proposals, not decisions. Comments marked "Not yet defined" list what a rule still needs before it could work.

## What is not settled

- **Twelve open design questions.** Several are constitutional, such as how three people can share an executive power that Article II vests in one President, and whether one person can be the Vice President nominee on two rival tickets.
- **The draft mechanism has no legal force** unless a court grants the Writ. Without that, it depends on the drafted person's consent.
- **The snap election needs a statute** that does not exist.
- **The charge channel is modelled only as far as referral to Congress.** The author's design proposes further rungs that are not modelled in the file.
- **Some statutory points are stated from memory** and marked as unverified in the comments.

Nothing here is legal advice.

## Versioning

The pseudocode uses semantic versioning. Any 0.x version is a draft under review and anything may change.

| Part | Changes when |
|---|---|
| MAJOR | The three-stage structure changes |
| MINOR | A rule, pledge or mechanism is added or removed |
| PATCH | Wording, corrections or comments are clarified |

## Contributing

Review and disagreement are the point. Open an issue or a pull request, and cite the open question (OPEN-n) or the rule you are addressing. Legal corrections with a source are especially welcome.

## Author

David Clayman, with drafting assistance from Claude. Part of [Lifesaver Labs](https://github.com/LifesaverLabs).

## License

[CC0 1.0 Universal](draftingprecedents/LICENSE). The work is dedicated to the public domain.
