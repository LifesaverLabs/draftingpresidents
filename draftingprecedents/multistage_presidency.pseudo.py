# Multistage Presidency: Lessig v2.0 Referendum
# Version 0.1.0 (2026-12-06). David Clayman, drafted with Claude.
#
# NOTE TO THE READER: this is a work in progress, shared as it stands. It
# is not a finished proposal. It illustrates the range of concerns and the
# programmatic logic the author would like to share. Twelve design
# questions remain open and are listed at the bottom. People named in
# roles have not all been asked, and nothing here commits them.
#
# Versioning (semantic): 0.x = draft under review, anything may change.
#   MAJOR  a change to the three-stage structure
#   MINOR  a rule, pledge or mechanism added or removed
#   PATCH  wording, corrections, clarified comments
#
# PSEUDOCODE for design review. Python-flavoured, not runnable.
#
# Purpose: this is a test case. The draft of Lessig is modelled here to
# establish a pattern that can carry a referendum candidacy like his, and the
# work behind it, into office, and to open the field for others to follow.
# The draft mechanics serve that aim. The person drafted chooses where to
# stand: see "enum Stance" for the positions and what each does to the case.
#
# Three stages, no more:
#   Stage 1  Fortnighter (catalytic starter): elected President, serves 1 to 2 weeks
#   Stage 2  Trinity Presidency: Lessig ascends from the VP slot, up to 6 months
#   Stage 3  Snap Election President: serves the rest of the term
#
# Term limits (22nd Amendment § 1). Only being ELECTED President counts
# toward the two-election limit, unless a person holds the office for more
# than two years of a term to which someone else was elected.
#   Fortnighter        elected President: one of two elections used
#   Lessig, the ascendent   ascend, serve under two years: both elections kept
#   Stage 3 successor  ascends, serves about 3.5 years: one election left
# So a headgroup Fortnighter with Lessig ascending preserves full
# two-term capacity for later election years for brief further Referendums. 
# If Lessig registers directly and is elected President, that uses one of his two elections.
# 
#
# "Writ ¶n" cites the Writ of Involuntary Candidacy v0.5.4 (Markdown copy in
# this folder). The Writ is an older version of this argument and may have
# drifted from the current logic model, so check each citation against the
# Writ before relying on it. Its mechanisms have legal force only if a court
# grants it; until then they are the campaign's own protocol.
#
# Design questions (OPEN-1 to OPEN-12) and their statuses are listed at the
# bottom of this file.


INAUGURATION = Jan 20, 2029
TERM_END     = Jan 20, 2033
CONFIRMATION_ALLOWANCE = 8 weeks   # assumed time for Congress to confirm a VP
GOOD_CAUSE_WINDOW = 30 days        # Writ ¶269(B)
QUESTION_PERIOD   = 1 week         # between a first and a second Sherman statement


enum Stance:
    # The spectrum of positions open to the person drafted. The choice is
    # theirs. The question to Lessig: which of these would you take?
    VOLUNTEER                # runs of their own accord
    WILLING_DRAFTEE          # accepts draft, pledges to serve
    QUIET_COOPERATOR         # neither endorses nor opposes; stays eligible
    RELUCTANT                # objects, but would serve if it succeeds
    SHERMAN                  # "I will not accept if nominated and will not
                             #  serve if elected" (Writ ¶195)
    SILENT

    # What each position does to the test case (DraftResponse.resolve):
    #   VOLUNTEER, WILLING_DRAFTEE,      the case advances at once: he STANDS. Volunteer calls for direct registration while Draftee status and QUIET_COOPERATOR, RELUCTANT, SILENT, and one unsettled SHERMAN below calls for the headgroup.
    #   QUIET_COOPERATOR, RELUCTANT      The least that advances it is
    #                                    QUIET_COOPERATOR: say nothing against
    #                                    it and stay eligible.
    #   SILENT, or one SHERMAN           the draft stays alive but stalls. It
    #                                    advances only if a court grants the Writ.
    #   two counted SHERMAN statements,  the draft ends: he is RELEASED.
    #   a week or more apart
    # Three other ways out, at any position: he shows good cause within 30
    # days (RELEASED); someone better or readier is found after a first
    # Sherman (RELEASED); or he names a Designee, and the case continues with
    # that person in his place.


enum Outcome:
    UNRESOLVED               # no answer yet, or no mechanism to act on it
    STANDS                   # is a candidate, willingly or as a conscript
    RELEASED                 # the draft is withdrawn
    DESIGNEE                 # names a Lessig Referendum Designee instead


# ---------------------------------------------------------------------------
# People and eligibility
# ---------------------------------------------------------------------------

class Person:
    name, birthdate, party, home_state
    stance: Stance = SILENT
    outcome: Outcome = None
    donor_status: {DONATED, PLEDGED, EQUIVALENT_SERVICE, MEDICALLY_DISQUALIFIED,
                   LEGALLY_DISQUALIFIED, DECLINED, UNKNOWN} = UNKNOWN

    def age_on(date) -> int                     # whole years


class Service:                                  # one person's planned time in a role
    person: Person
    role: {FORTNIGHTER, PRESIDENT_A, VICE_PRESIDENT, TRINITY_MEMBER, SUCCESSOR}
    start, end: date                            # end = last day in the role

    COMMAND_LINE = {FORTNIGHTER, PRESIDENT_A, VICE_PRESIDENT, SUCCESSOR}
    # Commander-in-Chief, or next in line to be


abstract class EligibilityRule:
    abstract def permits(s: Service) -> bool    # judged on that person's own window


class ConstitutionalRule(EligibilityRule):      # binding law (Art. II, 12th Am.)
    def permits(s):
        if s.role not in Service.COMMAND_LINE: return True
        p = s.person
        return p.natural_born and p.age_on(s.start) >= 35 and p.resident_14_years


class ConsentRule(EligibilityRule):             # candidacy only: ballot access
    def permits(s):
        return s.person.outcome == STANDS       # set by DraftResponse, by
                                                # volunteering, or by recruitment
    # The oath of office is a separate consent, and every stage requires it.
    # The Writ does not "require the Respondent to serve if elected" (¶116 E)
    # and it lapses at Electoral College certification (¶269 D). See OPEN-8.


class DonorRule(EligibilityRule):               # ticket pledge, not law
    # Each candidate donates a kidney or liver lobe, shows they already have,
    # or states publicly that they are medically or legally disqualified.
    # EQUIVALENT_SERVICE: a public-service act of comparable personal risk
    # (the "skydive equivalent"). What qualifies is not yet defined.
    # Clayman's reason: Presidents and Vice Presidents oversee a community
    # where about 100,000 people wait for a kidney or liver and many die for
    # lack of living donors. Declining to donate while holding that office
    # is, in his word, "chicken". A President who donated would lead by
    # example; the Vice President can be Acting President during surgery
    # and recovery (25th Am. § 3). (Waiting-list figure from memory.)
    def permits(s):
        return s.person.donor_status in {DONATED, PLEDGED, EQUIVALENT_SERVICE,
                                         MEDICALLY_DISQUALIFIED, LEGALLY_DISQUALIFIED}


# Openness rules. Clayman's reasons: loss of privacy is inherent in
# these roles.
#   1. Life history and medical history are to be mined for policy
#      understanding, with scalable, transformative impact.
#   2. Medical history is to be assessed in the open, so that adversaries
#      cannot hold it as a blackmail weapon.
#   3. Every party is free and clear of conflicts of interest, or declares
#      those that remain, and only allowable ones may remain.
# Life history: CivilRightsRecordRule covers its civil rights part. What else "life history" means is undefined.

class MedicalOpennessRule(EligibilityRule):     # ticket pledge, not law
    # Radical openness on medical records is a condition of service, at any
    # age (Clayman, proposed). Each person publishes their full medical
    # record before taking the role and keeps it current while serving.
    # Only exception: material where another identifiable person's privacy
    # is directly at issue. That material is withheld and nothing else is.
    # Not yet defined: which roles beyond the command line this covers (it
    # is applied to every role here); how far back the record goes; who
    # decides that a redaction is justified; how often "current" means.
    def permits(s):
        r = s.person.medical_record
        return (r.published_in_full(before=s.start)
                and r.kept_current(from=s.start, to=s.end)
                and all(x.protects_another_identifiable_person
                        for x in r.redactions))


class FinancialOpennessRule(EligibilityRule):   # ticket pledge, beyond current law
    # Every candidate is cleared of conflicts of interest before taking a
    # role, on full financial disclosure (Clayman, proposed). A conflict may
    # remain only if it is allowable and publicly declared. Natural family
    # ties and harmless community ties are allowable.
    # Same privacy exception as MedicalOpennessRule, and no other.
    # Existing law already requires a public financial disclosure report from
    # presidential and vice-presidential candidates, but the criminal
    # conflict-of-interest statute (18 U.S.C. § 208) exempts the President and
    # Vice President. (Both from memory; not checked in this review.) So the
    # clearance step binds as a pledge.
    # Not yet defined: what "full" covers (tax returns? spouse and family
    # holdings? how many years back?); who does the clearing; what counts
    # as a harmless community tie, and who judges "harmless"; whether
    # anything else is allowable; and what
    # cures a conflict that is not (divestiture, blind trust, recusal).
    def permits(s):
        f = s.person.finances
        return (f.disclosed_in_full(before=s.start)
                and f.kept_current(from=s.start, to=s.end)
                and all(x.protects_another_identifiable_person
                        for x in f.redactions)
                and all(c.allowable and c.publicly_declared
                        for c in s.person.conflicts_remaining(at=s.start)))


class CivilRightsRecordRule(EligibilityRule):      # ticket pledge, not law. OPEN-11
    # Naming (Clayman, proposed, "for better or worse"): what is now called a
    # criminal record is renamed a CIVIL RIGHTS RECORD. The natural question
    # on such a record: "Were you defending or eroding civil rights?"
    # Each candidate discloses to the public every civil rights experience
    # in their life (including everything now called criminal), whether or
    # not it was ever charged, and discusses how each could have been
    # prevented or resolved better.
    # Period: from the age of suffrage to the early debates, then ongoing,
    # whenever a serious issue arises that is or should be chargeable in our,
    # or their, model of justice, care and education.
    #
    # Clayman's reasons. It is like a confessional rite, a purge:
    #   1. it removes everything that could be used to blackmail a
    #      Presidential;
    #   2. centrally, it is a chance to talk about how things fail and go
    #      catastrophically wrong in the lives of people focused on
    #      interpersonal excellence and achievement;
    #   3. those who administer justice, care and education must do so
    #      without confusing conflicts of interest, hypocrisies, or
    #      undeclared experience biases;
    #   4. a true but denied and undisclosed charge, raised later against a
    #      public unprepared to understand it, either distracts from the
    #      rootsolving and prevention work, or comes too late to eliminate a
    #      candidate who should have been eliminated.
    #
    # CRUEL TRILEMMA (flagged by Clayman). The candidate must either
    #   a. disclose, and accept the exposure that follows;
    #   b. deny or omit, and be dishonest; or
    #   c. stay silent, and fail this rule.
    # It is a gauntlet Presidentials may need to be able to run. Clayman
    # leans hard in favour of it. The design is an open question for the
    # community (OPEN-11).
    #
    # Not yet defined:
    #   - whether "experiences" means the candidate's own conduct only, or
    #     also what was done to them or what they witnessed;
    #   - how the privacy exception applies when a disclosure identifies a
    #     victim or another participant;
    #   - what happens to uncharged conduct that can still be prosecuted
    #     or sued on: a public admission can be used as evidence;
    #   - who judges a disclosure complete, and whether any disclosed
    #     conduct bars service or all of it goes to the voters.
    def permits(s):
        h = s.person.civil_rights_record
        return (h.disclosed_in_full(from=s.person.age_of_suffrage,
                                    before=first_debate)
                and h.each_discussed("how prevented or resolved better")
                and h.kept_current(to=s.end))


class ServicePledgeRule(EligibilityRule):       # ticket pledges, not law
    # Conduct each person pledges before taking a role (Clayman, proposed
    # unless marked). permits() checks only that the pledges are signed;
    # keeping them is conduct in office.
    PRESIDENTS = {FORTNIGHTER, PRESIDENT_A, SUCCESSOR}

    SHARED_HARDSHIP = "all roles"
    # Be willing to go through the difficult or hellish experiences you
    # supervise, to understand in an embodied way the lives of those under
    # your care, such as people in jail or prison, or people who pick up
    # cigarette litter all their lives, and so to get things done.
    # Not yet defined: which experiences, for how long, and who verifies.

    LITTER_DUTY = "all roles"
    # Pick up trash on the street whenever you find it. The "Disney step":
    # no one is above city and community cleanliness duty.

    STEP_DOWN_AT_60 = PRESIDENTS
    # Resign if impeachment charges pass the House with 60% or more, so that
    # others, such as the Vice President, can step up.
    # Reason: two-thirds of the Senate to convict is out of reach when the
    # two major parties sit close to 50-50 and can hold their factions loyal
    # (Duverger's law).
    # The House impeaches by simple majority (Art. I § 2), so 60% is a higher
    # bar than impeachment itself; the pledge replaces the Senate trial.
    # Not yet defined: 60% of members voting or of the whole House; whether
    # the Vice President pledges the same; how the pledge is enforced (a
    # pre-signed resignation held in escrow would do it).

    DEPROTECTION = PRESIDENTS
    # No bodyguards, or very few. The President stays sensitive to the risk
    # of the decisions made, and able to hear and meet public outrage.
    # Clayman's reasons: gathering bodyguards to shield yourself from the
    # public is a step toward unaccountable opinion, and one of the most
    # important steps on the road to dictatorship: it immunises you from
    # the need to keep the affection of the people. A strong Presidency,
    # adept, suited and worth choosing, should not need such security, and
    # certainly not so much of it.
    # Source: Plato, Republic VIII, where the request for a bodyguard marks
    # the would-be tyrant.
    # Current law: Secret Service protection is statutory (18 U.S.C. § 3056),
    # and the President and Vice President are the ones who may not decline
    # it. (From memory; not checked in this review.) So the pledge needs a
    # change in the statute, or means "the least the law allows".
    # Not yet defined: how few is "very few"; whether the Vice President and
    # Presidents B and C pledge the same; and how this sits with a design
    # that depends on a few named people surviving short, fixed windows.

    FINGER_FOR_WAR = {PRESIDENT_A}
    # "At the arguably necessary extreme" (Clayman): President A is willing
    # to lose a finger for a declaration of war, by surgery, under
    # anaesthetic, with careful pain management and wound care.
    # Voluntary, and binding only by President A's own consent.
    # Not yet defined:
    #   - the trigger: Congress declares war (Art. I § 8), not the
    #     President. Is it signing a declaration, requesting one, or ordering
    #     hostilities without one? No war has been declared since 1942.
    #   - whether any surgeon may ethically remove a healthy finger;
    #   - whether it applies to the SUCCESSOR, who holds the same war powers
    #     for three and a half years.

    def permits(s):
        return all(s.person.has_signed(pledge)
                   for pledge in pledges_for(s.role))


class CommanderInChiefAgeRule(EligibilityRule):
    # No one serves as Commander-in-Chief, or next in line, past the highest
    # age of mandatory military retirement. 10 U.S.C. § 1253: general and
    # flag officers retire at 64; under (b)(1) the President may defer that
    # for an officer in a three- or four-star position, but not "beyond the
    # first day of the month following the month in which the officer
    # becomes 68 years of age."
    # Clayman's position: this follows from the statute and from the
    # "Anatomic Constitution". The statute's text does not reach the
    # President, so today the rule binds as a ticket pledge (Writ ¶¶15-18).
    #
    # Short-service exception (Clayman, proposed): a President past the age
    # date, whether elected directly or ascending, may serve only if all of
    # these hold:
    #   1. exhaustively thorough medical and cognitive testing BEFORE taking
    #      office;
    #   2. constant, close medical and neurological/cognitive review for the
    #      whole of the service;
    #   3. the whole service is 60 days or less; or up to 90 days, if the
    #      testing is repeated and freshly reviewed before day 60.
    # 90 days is absolute: no further extension on any showing. His reason:
    # an over-age Commander-in-Chief must never have enough time for a
    # "deception shell" to form around their true capacity.
    # The test and review results are published (MedicalOpennessRule).
    # Not yet defined: who tests and reviews, and what the tests cover.
    CAP_AGE = 68
    SHORT_SERVICE = 60 days
    EXTENSION     = 30 days
    PRESIDENTIAL = {FORTNIGHTER, PRESIDENT_A, SUCCESSOR}   # not VICE_PRESIDENT

    def retirement_date(p) -> date:
        b68 = p.birthdate + CAP_AGE years       # 68th birthday
        return first_day_of_following_month(b68)   # December rolls into January
        # Always within "68 years and 1 month". For Lessig (born June 3, 1961)
        # it is July 1, 2029; a flat 68 years + 1 month would be July 3.

    def latest_last_day(p) -> date:             # resign on or before this day
        return retirement_date(p) - 1 day

    def permits(s):
        if s.role not in Service.COMMAND_LINE: return True
        if s.end <= latest_last_day(s.person): return True
        if s.role not in PRESIDENTIAL: return False
        p = s.person                             # past the age date from here on
        if not p.passed_exhaustive_testing(before=s.start): return False
        if not p.under_constant_review(from=s.start, to=s.end): return False
        limit = SHORT_SERVICE
        if p.passed_exhaustive_testing(after=s.start, before=s.start + SHORT_SERVICE):
            limit += EXTENSION                   # refreshed, not carried over
        return (s.end - s.start) <= limit        # never more than 90 days
        # A SUCCESSOR serving to TERM_END must be born in January 1965 or later.
        # A Fortnighter past the age date is covered by the same exception:
        # tested before taking office and under constant review throughout,
        # even though the fortnight is far under 60 days.
        # Lessig's Stage 2 service is about 5 months, so the exception does
        # not apply, even extended, and June 30, 2029 stands.
        # OPEN-4: if the 60 days were instead counted from the age date, he
        #         could serve to August 29, 2029 (September 28 with the
        #         extension) and finish the 6 months himself, with no continuer
        #         needed.


# ---------------------------------------------------------------------------
# The charge channel (OPEN-12)
# ---------------------------------------------------------------------------

class ChargeChannel:
    # A standing public channel where any citizen can bring a charge against
    # a President and see it logically debated, discussed and quantified.
    #
    # Scales: algorithmically objective, with thresholds defined in advance.
    #   - internationally uniform, tightening over time to a degree agreed
    #     between nations, phased in, with some resignation allowances;
    #   - each sovereign suffraged democracy may tighten them further at
    #     home, by its own nomic will.
    #
    # Rungs, in order. Each needs a higher threshold than the one before.
    RUNGS = [NUDGE, PUBLIC_WARNING, FORMAL_FINDING, DEMAND_TO_CORRECT,
             REFERRAL_TO_CONGRESS]
    # Clayman's design continues past these rungs to physical force, applied
    # only by one appointed office. Claude declined to draft those rungs, so
    # they are not modelled here. The modelled exits from office are
    # ServicePledgeRule.STEP_DOWN_AT_60 and impeachment.
    #
    # Clayman's safety claim: this would likely make Presidents much SAFER.
    # A radicalised citizen who wants a place in history has, today, no
    # channel to carry a charge through. Given one, with the charge debated
    # and scored in public, fewer would act alone. He believes the
    # assassination attempts on President Trump would not have happened.
    # His example of the channel at work: growing signal and harmless steps
    # would have given Trump and his party many chances to decide what to do
    # about the prosecutability of January 6th, with fewer stall tactics,
    # with true jury judgment before he stood for or was irreversibly the nominee in the election, and to face his debate opponents.
    # Status of the claim: a hypothesis. It is untested, and it rests on the
    # channel being open and credible, not on what the last rung is.
    #
    # Popular acceptance threshold (Clayman, leaning in favour). The channel
    # has force only while the population measurably accepts its restraint
    # value, and only if that population is adequately cognitively free
    # when asked. The scale it anchors is the ISHS (International Standard
    # Hitler Scale), applied at national level, or at state level.
    # His reasons: it is a limit we accept on ourselves, and on others who
    # match the same pattern, in the interests of CALM; and it keeps pawns
    # from dying in body for kings who are, in practice, bodily
    # unaccountable.
    # Clayman states this for the office that holds his force rungs. It is
    # applied here to the channel as modelled.
    # Not yet defined: how acceptance is measured and what level is enough;
    # the test for "adequately cognitively free"; how often it is
    # re-measured; what CALM stands for; the ISHS itself.
    #
    # Not yet defined: who runs the channel and who appoints them; the
    # scales and thresholds themselves; how a frivolous or abusive charge is
    # screened out; what the international agreement is and who joins it.

    def bring(charge, citizen) -> Rung | None:
        if not (population.adequately_cognitively_free()
                and population.measured_acceptance(ChargeChannel) >= ACCEPTANCE_THRESHOLD):
            return None                          # no public mandate, no force
        score = debate_and_quantify(charge, in_public=True)
        return highest(r for r in RUNGS if score >= r.threshold)


# ---------------------------------------------------------------------------
# The draft: threshold, response, refusal
# ---------------------------------------------------------------------------

class DraftThreshold:                           # OPEN-10
    # What shows that a call is strong enough to draft "a candidate of merit"?
    CITIZEN_PANEL = 16 cross-signed citizens    # the Writ's grand-jury size
    POLLING       = 1 percent in a poll that names the person
    # Neither is settled, and neither forum (court, public draft) is chosen.

    def reached(p) -> bool


def is_paper_of_record(paper) -> bool:          # OPEN-1, proposed
    return (paper.circulation > 25_000
            or paper.is_regional_paper_of_a_smaller_city)
    # The Youngstown Vindicator is the model for the second test. It printed
    # about 25,000 daily when it closed in 2019, so ">" or ">=" matters.


class DraftResponse:
    # The Writ's only exit is good cause: unfitness or incapacity (¶266,
    # ¶269 C). The Sherman rules below are Clayman's model, not in the Writ.

    def resolve(p, draft_date, writ_granted) -> Outcome:
        if p.names_designee():                           # ¶1, ¶266
            return DESIGNEE
        if p.shows_good_cause(within=GOOD_CAUSE_WINDOW):
            return RELEASED
        if p.stance == SHERMAN:
            return resolve_sherman(p, writ_granted)
        if p.stance == SILENT:
            if today() < draft_date + GOOD_CAUSE_WINDOW:
                return UNRESOLVED                        # keep waiting
            return conscript(writ_granted)               # ¶269 C
        return STANDS                                    # every willing stance

    def counts(statement, p) -> bool:           # is this a Sherman on the record?
        return (DraftThreshold.reached(p)
                and any(is_paper_of_record(paper) for paper in statement.reported_by))

    def resolve_sherman(p, writ_granted) -> Outcome:
        first = p.sherman_statements[0]
        if not counts(first, p):
            return UNRESOLVED
        if someone_better_or_readier_than(p):            # OPEN-1: who judges?
            return RELEASED
        community.question_and_persuade(p, until=first.date + QUESTION_PERIOD)
        second = p.sherman_statement(after=first.date + QUESTION_PERIOD)
        if second and counts(second, p):
            return RELEASED                              # the double Sherman
        # OPEN-1: must the second statement give reasons of principle against
        #         the role itself (the conscientious objector standard), or is
        #         plain repetition enough? Clayman: "something in between".
        return conscript(writ_granted)   # one Sherman alone does not release

    def conscript(writ_granted) -> Outcome:
        if writ_granted:
            return STANDS        # OPEN-8: a candidate with no oath in view
        return UNRESOLVED        # without the Writ, no mechanism exists


class Condition:                                # an answer to "what would it take?"
    DEBATE_ACCESS = "a guaranteed place in the first Democratic debate"
    # In 2015 he "was excluded from the Democratic debates through rule
    # changes that effectively barred his participation" (Writ ¶61).
    # Proposed as a good-faith gesture by the DNC; not yet requested of it.
    # Clayman expects this would remove the risk of a first Sherman statement.
    # It applies only if Lessig registers directly as a presidential candidate
    # in the Democratic lane. Otherwise the Fortnighters debate.


# ---------------------------------------------------------------------------
# The Trinity (Stage 2 presidency)
# ---------------------------------------------------------------------------

class Trinity:
    a: Person                    # the official President under existing law
    b, c: Person                 # "Presidents B and C"
    # Proposed: Lessig as A; Barra and Gawande as B and C (not yet asked).
    # Posts for B and C, until constitutional law formalizes the Trinity:
    #   Special Counsel with the advice and consent of the Senate, or
    #   Special Advisors with the character of President B and C.
    # OPEN-2: a Senate-confirmed post must first exist in law (Art. II § 2:
    #         offices "which shall be established by Law"). If B is the continuer,
    #         B's post is the vice presidency, confirmed by both Houses.

    STRICT_NECESSITY = {CONSTITUTIONAL_REFORM, ORGANIC_LAW,
                        LIFE_AT_STAKE_WITH_COMPULSORY_ACTION}
    # e.g. whether the Presidents must carry out federal death sentences
    # themselves. lifesaverlabs.us also lists voting rights and suffrage; if
    # that is included, gerrymandering and RCV are decided by A alone.

    def decide(question) -> Decision:
        if question.kind in STRICT_NECESSITY:
            return a.decide(question)    # B and C cannot override by majority;
                                         # each may sit out as a conscientious
                                         # objector
        return majority_of(a, b, c)
        # OPEN-2: Article II vests the executive power in one President, so
        #         majority rule binds A by pledge, not by law.

    def on_duty(time) -> set[Person]:
        # day, evening and night shifts with overlaps and handoffs; all three
        # together when needed

    def presidents_questions(congress):
        for p in [a, b, c]:
            assert p.present or congress.released(p)


enum VPPlan:                     # OPEN-5: how the VP slot is filled in Stage 2
    # "Continuer": the Trinity member (B or C) who takes over as President A
    # at Lessig's age date and completes the 6 months.
    TRINITY_CONTINUER            # B or C is confirmed as Vice President
    UNFILLED                     # the Speaker of the House is next in line
    VP_TRINITY                   # one official VP plus two advisers, modelling
                                 # the office on "community vice"
    FORTNIGHTER                  # the Fortnighter cycles down into the slot
    # Whichever is chosen needs a majority of both Houses (25th Am. § 2) and
    # should be announced, with reasons, before the general election.
    # Only TRINITY_CONTINUER lets Gawande or Barra take over at Lessig's age date
    # (OPEN-4): a President is succeeded by the Vice President, no one else.
    # Under VP_TRINITY or FORTNIGHTER the sitting VP must resign before the
    # Stage 3 successor can be nominated.
    #
    # OPEN-5, the last month (after Lessig's age date, continuer as President A):
    # Clayman has no proposal yet. The Fortnighter returning as VP is his
    # "suboptimal" fallback, valued for bracketing the term at both ends.
    # Constraint: the snap-election winner becomes President only from the VP
    # slot, so the winner must hold it by stage2_end. A different VP for that
    # month would need a confirmation of their own, then a resignation, then
    # the winner's confirmation, all inside 26 to 33 days.
    # Proposal (Claude): the winner is the last-month VP, and the
    # Fortnighter backfills Lessig's Trinity seat as an adviser, which needs
    # no confirmation and keeps the bracket.


# ---------------------------------------------------------------------------
# Stage 0: the campaign (multi-arm race)
# ---------------------------------------------------------------------------

class CampaignArm:
    fortnighter: Person          # runs for President in one lane
    lane: {REPUBLICAN, DEMOCRATIC, FORWARD, NO LABELS, LIBERTARIAN, GREEN, INDEPENDENT}
    pledge = "serve one to two weeks, resign, hand over to the Trinity"
    # A Fortnighter who will be past the age date on INAUGURATION must also
    # pass exhaustively thorough medical and cognitive testing before taking
    # office, and stay under constant review for the fortnight
    # (CommanderInChiefAgeRule). Ticket.validate enforces it.

    def __init__(fortnighter, lane):
        fortnighter.stance = VOLUNTEER           # an arm exists only by its
        fortnighter.outcome = STANDS             # Fortnighter's own choice

    def win_nomination() -> bool      # donor counts, polling, debate thresholds


class MultiArmCampaign:
    arms: list[CampaignArm]      # Clayman (R); Courchaine or Siffert (D), if they agree
    trinity: Trinity

    def run() -> Ticket:
        # Each arm is a complete ticket with Lessig in its VP slot, so the
        # handover is the same promise whichever arm wins. Cross-party
        # pairings of two Fortnighters are not the plan: they would leave
        # the VP slot without Lessig.
        tickets = [Ticket(president=arm.fortnighter, vice_president=trinity.a)
                   for arm in arms if arm.win_nomination()]
        # OPEN-6: if two arms are nominated, Lessig is the VP nominee on two
        #         rival tickets. Electors vote for Vice President on a
        #         separate ballot (12th Am.), so his votes from both arms
        #         would be counted together. Party rules (Writ ¶¶248-250) and
        #         state ballot laws on this are not yet checked.
        return general_election(tickets)         # None if no arm wins


class Ticket:
    president: Person            # the Fortnighter
    vice_president: Person       # exactly one person

    def validate(rules, schedule):
        for service in schedule.services:
            for rule in rules:
                assert rule.permits(service)
        # OPEN-7: a state's electors cannot vote for a President and a Vice
        #         President who are both inhabitants of that state (12th Am.).
        #         Only this pair is tested, not the Trinity. "Inhabitant"
        #         was read as physical presence plus intent to make the state
        #         home by one district court, when denying an injunction in a
        #         case it dismissed for lack of standing (Jones v. Bush,
        #         122 F. Supp. 2d 713 (N.D. Tex. 2000)).
        assert president.home_state != vice_president.home_state


class Schedule:                                  # every date, fixed before the campaign
    services: list[Service]
    lessig_out, stage2_end, snap_called_by, successor_nominated: date

    def plan(ticket, trinity, vp_plan, continuer=None) -> Schedule:
        fortnighter, lessig = ticket.president, ticket.vice_president
        handover   = INAUGURATION + HandoverStage.duration   # Jan 27 to Feb 3, 2029
        six_months = handover + ReformStage.requested        # Jul 27 to Aug 3, 2029
        lessig_out = min(six_months,
                         CommanderInChiefAgeRule().latest_last_day(lessig))
        # OPEN-4: Lessig is 68 on June 3, 2029, so lessig_out = June 30, 2029:
        #         about 5 months as President A.

        services = [Service(fortnighter, FORTNIGHTER, INAUGURATION, handover),
                    Service(lessig, PRESIDENT_A, handover, lessig_out)]

        if lessig_out < six_months and vp_plan == TRINITY_CONTINUER:
            assert continuer in {trinity.b, trinity.c}
            stage2_end = six_months
            services += [Service(continuer, VICE_PRESIDENT, handover, lessig_out),
                         Service(continuer, PRESIDENT_A, lessig_out + 1 day, stage2_end)]
            # The continuer is nominated at the handover and has until June 30 to
            # be confirmed. The Trinity slot Lessig leaves is backfilled.
            # (If the continuer is Mary Barra, born Dec 24, 1961, her own age
            # date is Dec 31, 2029: no conflict with this window.)
            successor_nominated = lessig_out + 1 day     # the VP slot opens July 1
            snap_called_by = successor_nominated - SnapElection.window   # ~May 2
            # OPEN-5: that leaves 26 to 33 days to confirm the successor,
            #         against an allowance of 8 weeks.
        else:
            stage2_end = lessig_out                      # Stage 2 runs 5 months
            successor_nominated = stage2_end - CONFIRMATION_ALLOWANCE
            snap_called_by = successor_nominated - SnapElection.window   # ~Mar 6
            # About 5 weeks after the handover. The two Section 2
            # confirmations so far took about 8 weeks (Ford, 1973) and about
            # 4 months (Rockefeller, 1974).

        for member in [trinity.b, trinity.c]:
            services += [Service(member, TRINITY_MEMBER, handover, stage2_end)]
        return Schedule(services, lessig_out, stage2_end,
                        snap_called_by, successor_nominated)


# ---------------------------------------------------------------------------
# Stages 1 to 3
# ---------------------------------------------------------------------------

abstract class Stage:
    abstract def execute(state, schedule) -> state

    def succeed(state):                          # shared by every handover
        assert state.vice_president is not None
        state.president.resign()
        state.president = state.vice_president   # 25th Amendment, Section 1
        state.vice_president = None              # office is vacant until refilled
        return state
        # While the office is vacant, the Speaker of the House is the one who
        # would act as President (3 U.S.C. § 19).

    def nominate_vp(state, nominee):             # 25th Amendment, Section 2
        if state.vice_president is not None:
            state.vice_president.resign()        # the slot must be vacant first
            state.vice_president = None
        state.president.nominate_vp(nominee)
        state.pending_vp = nominee

    def confirmed(state) -> bool:                # majority of both Houses
        if state.pending_vp and state.congress.has_confirmed(state.pending_vp):
            state.vice_president, state.pending_vp = state.pending_vp, None
        return state.pending_vp is None and state.vice_president is not None


class HandoverStage(Stage):                      # Stage 1: the Opening Move Fortnight
    duration = 1 to 2 weeks
    def execute(state, schedule):
        return succeed(state)                    # Fortnighter out, Lessig in


class SnapElection:                              # OPEN-3
    window = 60 days
    # Proposed: enacting it is the new Congress's first priority, written so
    # that it can be reused (recall, later snap elections). The statute must
    # be law before schedule.snap_called_by, and its rules published before
    # the general election (Writ ¶5).
    # OPEN-3: a statute can run the election and certify a winner. The winner
    #         takes office only when the President nominates and both Houses
    #         confirm (25th Am. § 2). Those two acts rest on pledges.
    def hold(called_on) -> Person                # result about 60 days later


class ReformStage(Stage):                        # Stage 2: the Trinity Presidency
    requested = 6 months                         # v1.0 said 53 to 60 days
    REFORMS = [CAMPAIGN_FINANCE, GERRYMANDERING, RCV, ...]

    def execute(state, schedule):
        interim = {TRINITY_CONTINUER: state.continuer, UNFILLED: None,
                   VP_TRINITY: state.vp_trinity_lead,
                   FORTNIGHTER: state.fortnighter}[state.vp_plan]
        if interim:
            nominate_vp(state, interim)          # at once, on the handover day
        state.congress.asked_to_enact(SnapElection)   # first priority (OPEN-3)

        for day in each day until schedule.stage2_end:    # driven by the calendar
            confirmed(state)                              # poll Congress

            if day == schedule.snap_called_by:
                if not state.congress.has_enacted(SnapElection):
                    return halt()                # OPEN-3: no statute, no election
                state.election = SnapElection().hold(called_on=day)
            if state.election.result_in and state.winner is None:
                state.winner = state.election.winner
                state.winner.outcome = STANDS    # standing in it is consent

            if day == schedule.lessig_out + 1 day and state.vp_plan == TRINITY_CONTINUER:
                if state.vice_president is not state.continuer:
                    return halt()                # OPEN-5: continuer not confirmed in time
                state = succeed(state)           # the continuer becomes President A
                state.trinity.a = state.continuer     # and Lessig's slot is backfilled

            if day >= schedule.successor_nominated and state.winner \
                    and state.pending_vp is None and state.vice_president is not state.winner:
                nominate_vp(state, state.winner) # an interim VP resigns first

            reform = next_unpassed(REFORMS)
            if reform and state.trinity.decide(reform) and state.congress.pass(reform):
                state.reforms_passed.add(reform)
        # The stage ends on schedule.stage2_end whether or not every reform
        # passed: the age rule and the 6-month limit are fixed dates.
        return state


class SuccessionStage(Stage):                    # Stage 3: Snap Election President
    def execute(state, schedule):
        successor = state.winner                 # nominated during Stage 2
        service = Service(successor, SUCCESSOR, schedule.stage2_end, TERM_END)
        for rule in MultistagePresidency.rules:  # same rules as the ticket
            assert rule.permits(service)

        if not confirmed(state) or state.vice_president is not successor:
            return halt()                        # OPEN-5: the President stays
                                                 # past the date, or resigns
                                                 # and the Speaker acts
        return succeed(state)                    # successor serves ~3.5 years


# ---------------------------------------------------------------------------
# Orchestrator
# ---------------------------------------------------------------------------

class MultistagePresidency:
    rules = [ConstitutionalRule(), ConsentRule(), DonorRule(),
             MedicalOpennessRule(), FinancialOpennessRule(),
             CivilRightsRecordRule(), ServicePledgeRule(),
             CommanderInChiefAgeRule()]

    def main(lessig, arms, vp_plan, continuer=None, writ_granted=False):
        lessig.stance, conditions = ask(lessig, "Will you run? What would it take?")
        draft_date = today()                         # or the day the Writ is served
        pursue(conditions)                           # e.g. Condition.DEBATE_ACCESS

        if lessig.stance == VOLUNTEER and lessig.registers_directly:
            return renegotiate_order_with(lessig)    # he heads a ticket himself
                                                     # (OPEN-9); Clayman and equivalent in other major party steps down

        lessig.outcome = DraftResponse().resolve(lessig, draft_date, writ_granted)
        if lessig.outcome in {RELEASED, UNRESOLVED}:
            return halt()                            # UNRESOLVED: OPEN-1, OPEN-10
        if lessig.outcome == DESIGNEE:
            return main(lessig.designee, arms, vp_plan, continuer, writ_granted)

        trinity  = Trinity(a=lessig, b, c = recruit_with_consent())
        trinity.b.outcome = trinity.c.outcome = STANDS   # only by their consent
        ticket   = MultiArmCampaign(arms, trinity).run()
        if ticket is None:
            return halt()                            # no arm won
        schedule = Schedule.plan(ticket, trinity, vp_plan, continuer)
        ticket.validate(rules, schedule)             # in practice, before the vote

        if not lessig.will_take_oath():
            return halt()                            # OPEN-8: not a real stop.
            # The Fortnighter is President-elect and pledged to resign.
        state = inaugurate(ticket, on=INAUGURATION)
        state.trinity, state.vp_plan, state.continuer = trinity, vp_plan, continuer
        state.fortnighter = ticket.president
        for stage in [HandoverStage(), ReformStage(), SuccessionStage()]:
            state = stage.execute(state, schedule)
        return state


# ---------------------------------------------------------------------------
# Design questions and their statuses
# ---------------------------------------------------------------------------
#
# Design patterns suggested by Clayman, 2026-12-05. Not final. Open for deep debate.
#   OPEN-1  PROPOSED: a Sherman statement counts when a newspaper of record
#           reports it. OPEN: who judges "better or readier"; whether the
#           second statement needs reasons of principle.
#   OPEN-2  PROPOSED: Trinity = official President A plus Presidents B and C.
#           OPEN: majority rule binds A only by pledge; the posts for B and C.
#   OPEN-3  PROPOSED: Congress creates the snap election by statute, first.
#           OPEN: the statute cannot make the nomination or the confirmation.
#   OPEN-4  PROPOSED: Lessig leaves at the age rule; Gawande or Barra completes
#           the 6 months. This requires that continuer to be Vice President first.
#   OPEN-5  PROPOSED: the Stage 2 presidents choose how to fill the VP slot and
#           should say so in advance. OPEN: only one option fits OPEN-4, and
#           it leaves about 4 weeks to confirm the Stage 3 successor.
#   OPEN-6  PROPOSED: each arm is a full ticket with Lessig as its VP.
#           OPEN: can one person be VP nominee on two rival tickets?
#   OPEN-7  PROPOSED: each Fortnighter must live in a different state from Lessig.
#   OPEN-8  OPEN only on the conscript path: a VP-elect drafted against his
#           will who then declines the oath. Every stage requires the oath.
#   OPEN-9  PROPOSED: VP slot, unless Lessig registers directly.
#   OPEN-10 OPEN: what threshold justifies a draft, and in which forum.
#   OPEN-11 OPEN, for the community: the design of CivilRightsRecordRule, which
#           puts candidates to a cruel trilemma. Clayman leans hard in favour.
#   OPEN-12 OPEN: the charge channel. Its scales, thresholds, operator and
#           last rung are undefined. Clayman proposes force rungs; they are
#           not modelled here.
