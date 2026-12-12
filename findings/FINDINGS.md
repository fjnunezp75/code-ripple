# Code Ripple — verified drafting defects in current US federal tax law

Corpus: title 26, United States Code, as amended through Public Law 119-154 (December 2, 2026), official OLRC XML. Each finding below passed: (1) verbatim check of every quotation against the official text; (2) an adversarial legal review that tried to find a provision, guidance or prior publication that defeats it; (3) a Savant absence check with the entire Code in context; (4) a search for prior publication (JCT JCS-1-26, US Code editors' notes, IRS/Treasury guidance, bar reports, web).

> Drafting defects in statutory text, not policy views and not tax advice. "Not found published" is as of December 2026.

## 1. Refinancing a pre-2018 mortgage loses the $1 million grandfather (26 USC 163(h)(3)(F)(ii)(I))

**Provisions:** 26 USC 163(h)(3)(F)(ii)(I) — related: 26 USC 163(h)(3)(F)(i)(III); 26 USC 163(h)(3)(F)(i)(IV); 26 USC 163(h)(3)(F)(i)(V); 26 USC 163(h)(3)(B)

**In plain English.** The 2025 law moved the rule that lets mortgages taken out on or before December 15, 2017 keep the old $1,000,000 limit from subclause (III) to subclause (IV), and put a new mortgage-insurance-premium rule in (III). It updated one cross-reference to the moved rule but not the refinancing rule, which still says a refinanced loan is treated as incurred on the original date only 'for purposes of clause (i)(III)'. Clause (i)(III) no longer contains any date test, so, read literally, a refinanced pre-2018 loan is a post-2017 loan subject to the $750,000 cap. The amendment applies to taxable years beginning after December 31, 2025, so 2026 returns (due April 2027) are the first affected.

**What the statute says (verbatim, official text):**

> such refinanced indebtedness shall be treated for purposes of clause (i)(III) as incurred on the date that the original indebtedness was incurred

> (III) Mortgage insurance premiums treated as interest Clause (iv) of subparagraph (E) shall not apply.

**Why it is a defect.** Pub. L. 119-21 §70108 inserted a new subclause (III) on mortgage insurance premiums, renumbered the December 15, 2017 grandfather rule as subclause (IV), and conformed the cross-reference in subclause (V), but not the one in the refinancing rule. The refinancing rule therefore deems refinanced debt incurred on the original date only 'for purposes of clause (i)(III)', which is now the mortgage-insurance rule and has no date test, so refinanced grandfathered debt counts as incurred on the refinancing date and loses the $1,000,000 limit. Example: a 2015 mortgage of $1,000,000 refinanced at a $950,000 balance in 2026 now falls under the $750,000 cap, and interest on $200,000 (about $13,000 a year at 6.5 percent) is disallowed. Clause (ii) does nothing except preserve the grandfather on refinancing, so this result is plainly unintended.

**Who is affected.** Homeowners with grandfathered acquisition debt above $750,000 (up to $1,000,000) who refinance. Illustration: on $1,000,000 refinanced at 6.5%, interest on the $250,000 above the cap is about $16,250 a year; at a 35% marginal rate that is roughly $5,700 a year of extra tax on a literal reading.

**Suggested technical correction.** In section 163(h)(3)(F)(ii)(I), strike “clause (i)(III)” and insert “clause (i)(IV)”.

**Verification trail.**

- Found by: Claude agent with grep; independently also by the deterministic stale-reference scanner, a second, independent Claude agent run.
- Quotations: verified verbatim against the official text.
- Adversarial review: passed (no provision, guidance or publication found that resolves it).
- Savant absence check (entire Code in context): **DEFECT_CONFIRMED**. The text of 163(h)(3)(F)(ii)(I) as given does say what the claim says: the deemed-incurrence rule runs only 'for purposes of clause (i)(III)'. In the same subsection, clause (i)(III) is now the mortgage insurance premium rule, which contains no date test, while the December 15, 2017 grandfather is clause (i)(IV)'s 'Subclause (II) shall not apply to any indebtedness incurred on or before December 15, 2017'. The conforming update in clause (i)(V), which refers to 'subclause (IV)', shows the renumbering occurred and that cross-references to the grandfather were otherwise updated, leaving the refinancing reference as the outlier. No other provision in the Code (no coordination rule, definition, effective-date rule, or regulatory authority in section 163) renumbers or redirects that reference or preserves grandfather treatment for refinancings, and section 108(h)(2)'s coordination sentence only tells the reader to apply another provision without regard to this subparagraph. The result is that refinancing grandfathered debt after 2017 forfeits the $1,000,000 limit, which is contrary to the evident purpose of the refinancing rule.
- Prior publication: none found in JCT JCS-1-26, US Code editors' notes, IRS guidance, NYSBA reports 1527/1537 or web searches.

## 2. IRA custodians exposed to a double penalty by a stale cross-reference (26 USC 6693(a))

**Provisions:** 26 USC 6693(a) (last sentence) — related: 26 USC 6724(d)(2)(X); 26 USC 6724(d)(2)(Z); 26 USC 6722; 26 USC 6652(e); 26 USC 530A(i)

**In plain English.** Section 6693(a) penalizes failures to file IRA reports but excludes the IRA payee statement, which is penalized under the general information-return rules instead. Its last sentence points to that statement as 'section 6724(d)(2)(X)'. After repeated re-lettering of the 6724(d)(2) list, (X) is now the section 6053 tip statement and the IRA payee statement is (Z). The parallel reference in 6652(e) was corrected in 2018; this one never was, and the 2025 amendment to 6693(a) left it untouched.

**What the statute says (verbatim, official text):**

> This subsection shall not apply to any report which is an information return described in section 6724(d)(1)(C)(i) or a payee statement described in section 6724(d)(2)(X).

> (X) section 6053(b) or (c) (relating to reports of tips),

**Why it is a defect.** The sentence is meant to keep 408(i) IRA reports, which are already penalized under 6721 and 6722, out of the $50 penalty in 6693(a). After later redesignations in 6724(d)(2), the 408(i) payee statement is now subparagraph (Z), while (X) is the 6053 tip statement, which 6693 never covers. The parallel cross-reference in 6652(e) was corrected in 2018, but 6693 was not, including when the 2025 Act amended 6693(a)(2) to add Trump accounts. As a result, a custodian that fails to furnish 408(i) statements to 10,000 IRA owners is exposed to $500,000 under 6693(a) on top of the 6722 penalty (about $3,400,000 at roughly $340 per statement). The exclusion meant to prevent exactly that double penalty does nothing.

**Who is affected.** Trustees and custodians that furnish IRA statements: on the literal text a missed IRA payee statement can draw both the $50 6693 penalty and the 6722 penalty.

**Suggested technical correction.** Amend the last sentence of section 6693(a) by striking 'section 6724(d)(2)(X)' and inserting 'section 6724(d)(2)(Z)'.

**Verification trail.**

- Found by: Claude agent with grep.
- Quotations: verified verbatim against the official text.
- Adversarial review: passed.
- Savant absence check (entire Code in context): **DEFECT_CONFIRMED**. The cited text is accurate: section 6693(a)'s last sentence refers to payee statements in section 6724(d)(2)(X). In the current list, (X) is the section 6053 tip statement, while the 408(i) payee statement furnished to IRA owners is (Z). Section 6724(d)(1)(C)(i) covers the separate 408(i) information return made to the Secretary, so that first prong may exclude the return-to-Secretary side, but it does not cover the payee statement furnished to the IRA owner. No other provision in the Code coordinates section 6693(a) with section 6722 for that payee-statement failure, and the correct (AA) reference in section 6652(e) does not apply to section 6693. Thus the claimed defect is confirmed as to the 408(i) payee statement, though the statement that the exclusion 'does nothing' is too broad as to the information return to the Secretary.
- Prior publication: none found.

## 3. Research-credit controlled-group rule points to the wrong paragraph (26 USC 280C(c)(3))

**Provisions:** 26 USC 280C(c)(3) — related: 26 USC 280C(b)(3); 26 USC 280C(b)(4); 26 USC 41(f)(1)

**In plain English.** The research-credit coordination rule says 'paragraph (3) of subsection (b) shall apply' for controlled groups. Since 2017, 280C(b)(3) is the reduced-credit election for the orphan-drug (section 45C) credit; the controlled-group rule moved to (b)(4). The Treasury regulation (1.280C-4) still uses the old numbering.

**What the statute says (verbatim, official text):**

> (3) Controlled groups Paragraph (3) of subsection (b) shall apply for purposes of this subsection.

> (4) Controlled groups In the case of a corporation which is a member of a controlled group of corporations (within the meaning of section 41(f)(5))

**Why it is a defect.** Section 280C(c)(3), part of the 280C(c) amended by P.L. 119-21, applies 'paragraph (3) of subsection (b)' to the research credit. In subsection (b), paragraph (3) is the 45C 'Election of reduced credit'; the controlled-group rule is paragraph (4). Read literally, the R&D controlled-group rule imports a second, redundant reduced-credit election and gives no authority to apply the 174A reduction on a group basis. Example: a three-member controlled group computes one research credit of $3,000,000 under section 41(f)(1) and allocates it among members. No operative rule says how each member's domestic R&E is reduced under (c)(1), or whether the (c)(2) election is made member by member or for the group. The heading 'Controlled groups' shows the intended target is (b)(4). The 2025 revival of the deduction reduction for domestic R&E makes this mismatch decisive again.

**Who is affected.** Research-intensive controlled groups and their advisers: the statutory controlled-group rule for the research-credit reduction is mis-cited.

**Suggested technical correction.** In section 280C(c)(3), strike 'Paragraph (3) of subsection (b)' and insert 'Paragraph (4) of subsection (b)'.

**Verification trail.**

- Found by: Claude agent with grep.
- Quotations: verified verbatim against the official text.
- Adversarial review: passed.
- Savant absence check (entire Code in context): **DEFECT_CONFIRMED**. The cited text is accurately quoted: 280C(c)(3) is headed "Controlled groups" but directs application of subsection (b)(3). In the Code as given, (b)(3) is the reduced-credit election for qualified clinical testing under section 45C, while the controlled-group rule is (b)(4). Section 41(f)(1) aggregates controlled-group members for computing the research credit, but it does not supply the missing 280C(c) rule for reducing domestic R&E on a group basis or for allocating that reduction among members. No other provision, definition, coordination rule, or effective-date rule in the Code resolves the mismatch.
- Prior publication: none found.

## 4. Energy-credit recapture for progress expenditures points to the phase-out rules (26 USC 50(a)(2)(E))

**Provisions:** 26 USC 50(a)(2)(E) — related: 26 USC 48E(d)(1); 26 USC 48E(e)(4); 26 USC 6418(g)(4)

**In plain English.** The recapture rule for credits claimed on progress expenditures lists the parallel provisions of each investment credit. For the clean-electricity investment credit it cites 48E(e), which is the phase-out, instead of 48E(d)(1), the progress-expenditure rule. The error dates from 2022 and survived the 2025 rewrite of 48E, which now terminates wind and solar credits for property placed in service after 2027.

**What the statute says (verbatim, official text):**

> Rules similar to the rules of this paragraph shall apply in cases where qualified progress expenditures were taken into account under the rules referred to in section 48(b), 48A(b)(3), 48B(b)(3), 48C(b)(2), 48D(b)(5), or 48E(e).

> Certain progress expenditure rules made applicable Rules similar to the rules of subsections (c)(4) and (d) of section 46

**Why it is a defect.** Every other cite in this list points to the progress-expenditure rule of the relevant credit, but the 48E progress-expenditure rule is in 48E(d)(1); 48E(e) is the phase-out subsection, now containing the 2025 wind/solar termination in (e)(4), and refers to no progress-expenditure rules. As a result there is no statutory recapture of 48E credits taken on qualified progress expenditures when the property never becomes creditable. The 2025 termination makes this concrete: a wind farm with a multi-year build that claims 48E progress-expenditure credits on 2026-2027 spending and is then placed in service in 2028 (after December 31, 2027) is outside 48E under (e)(4), yet 50(a)(2) cannot recapture the credits already taken (e.g., 30% of $300m of progress expenditures, $90m). Section 50(a) was amended by the same Act without correcting the cite.

**Who is affected.** Projects that claimed 48E credits on construction-period expenditures and are never placed in service: the recapture cross-reference does not reach them on its terms.

**Suggested technical correction.** In section 50(a)(2)(E), strike “48E(e)” and insert “48E(d)(1)”.

**Verification trail.**

- Found by: Claude agent with grep.
- Quotations: verified verbatim against the official text.
- Adversarial review: passed.
- Savant absence check (entire Code in context): **DEFECT_CONFIRMED**. The main text does say what the claim says: 50(a)(2)(E) lists 48E(e) among the progress-expenditure rules. But 48E(d)(1) is the provision that actually applies the section 46 progress-expenditure rules, while 48E(e) is the credit phase-out, now including the 2025 wind/solar termination in 48E(e)(4). Section 6418(g)(4) only bars elective payment or transfer of credits allowed under progress-expenditure rules; it does not supply recapture. No general coordination rule, transition rule, or other Code provision restores the missing recapture for 48E progress expenditures. Thus the mismatch produces the claimed gap.
- Prior publication: none found.

## 5. Small agri-biodiesel recapture tax stuck at 10 cents after the credit doubled to 20 cents (26 USC 40A(d)(3)(C))

**Provisions:** 26 USC 40A(d)(3)(C) — related: 26 USC 40A(b)(4)(A); 26 USC 40A(d)(3)(A) and (B); 26 USC 6418(f)(1)(A)(xii)

**In plain English.** The 2025 law doubled the small agri-biodiesel producer credit from 10 to 20 cents a gallon. The recapture tax for fuel not used as required still says 10 cents, while the two neighbouring recapture rules are tied to the credit rate actually allowed.

**What the statute says (verbatim, official text):**

> then there is hereby imposed on such person a tax equal to 10 cents a gallon for each gallon of such agri-biodiesel.

> The small agri-biodiesel producer credit of any eligible small agri-biodiesel producer for any taxable year is 20 cents for each gallon of qualified agri-biodiesel production of such producer.

**Why it is a defect.** Pub. L. 119-21 doubled the small agri-biodiesel producer credit from 10 to 20 cents a gallon (and extended it through 2026 and made it transferable), but the recapture tax imposed when the fuel is not used for a qualifying purpose still reads '10 cents a gallon'. The other two recapture taxes in the same paragraph are pegged to 'the rate applicable under subsection (b)(1)(A)' and '(b)(2)(A)', showing the design is full recapture of the credit. Example: a producer claims $3,000,000 on the 15,000,000-gallon cap; if the fuel is diverted to a non-qualifying use, the recapture tax is only $1,500,000, leaving $1,500,000 of credit for non-qualifying fuel.

**Who is affected.** Small producers and buyers who divert fuel: on the literal text only half of the credit is recaptured.

**Suggested technical correction.** In section 40A(d)(3)(C), strike “10 cents a gallon” and insert “the rate applicable under subsection (b)(4)(A)”.

**Verification trail.**

- Found by: Claude agent with grep.
- Quotations: verified verbatim against the official text.
- Adversarial review: passed.
- Savant absence check (entire Code in context): **DEFECT_CONFIRMED**. The cited text is accurate: section 40A(b)(4)(A) allows 20 cents per gallon, while section 40A(d)(3)(C) recaptures a flat '10 cents a gallon' when the fuel is not used for a purpose described in section 40A(b)(4)(B). The sibling recapture provisions in (d)(3)(A) and (B) are keyed to 'the rate applicable under subsection (b)(1)(A)' and '(b)(2)(A)', i.e., full recapture, and section 6418(f)(1)(A)(xii) makes this credit transferable, increasing the revenue exposure. A search of the whole Code found no coordination rule, notwithstanding clause, definition, effective-date or transition rule, or regulatory authority that ties the (d)(3)(C) recapture amount to the credit actually determined. Section 40A(g)'s termination dates (after December 31, 2026, for this credit) concern when the credit may be claimed, not the recapture rate. Thus the discrepancy is unremedied in the enacted text.
- Prior publication: none found.

## 6. Venture funds distributing small-business stock still face a 5-year rule the 2025 law shortened to 3 (26 USC 1202(h)(2)(C))

**Provisions:** 26 USC 1202(h)(2)(C) — related: 26 USC 1202(g)(2)(A); 26 USC 1202(a)(1)(B); 26 USC 1202(c)(1)(B); 26 USC 1045(b)(5)

**In plain English.** The 2025 law lets qualified small business stock acquired after July 4, 2025 earn a partial exclusion after 3 years and conformed several references. It did not conform 1202(h)(2)(C), which preserves QSBS status for stock a partnership distributes to its partners only 'without regard to the 5-year holding period requirement'.

**What the statute says (verbatim, official text):**

> (C) from a partnership to a partner of stock with respect to which requirements similar to the requirements of subsection (g) are met at the time of the transfer (without regard to the 5-year holding period requirement).

> which was held by such entity for at least 3 years (more than 5 years in the case of stock acquired on or before the applicable date)

**Why it is a defect.** P.L. 119-21 replaced the single 5-year holding rule with a 3-year rule for stock acquired after July 4, 2025 and conformed (b)(2), (g)(2)(A) and (j)(1)(A), but left (h)(2)(C), which lets a partnership distribute QSBS in kind only if the (g) requirements are met 'without regard to the 5-year holding period requirement'. For post-enactment stock the (g)(2)(A) requirement is a 3-year requirement, which the parenthetical does not waive. Example: a venture fund buys post-enactment stock in January 2026 and distributes it to its partners in December 2027 after 23 months. Section 1202(h) then does not apply, so the partners did not acquire the stock 'at its original issue' under (c)(1)(B), and the stock is not QSBS in their hands. A partner who sells in 2031 at a $5,000,000 gain gets no exclusion instead of 100% (about $1.19M of tax). Pre-enactment stock still gets the waiver. Conforming the three neighbouring provisions and not this one shows an oversight; the parenthetical exists to waive whatever holding period applies.

**Who is affected.** Partners in venture and private-equity funds that distribute QSBS held less than 5 years: whether the stock keeps its status in their hands is uncertain on the text; the exclusion at stake can reach millions per partner and issuer.

**Suggested technical correction.** In section 1202(h)(2)(C), strike 'the 5-year holding period requirement' and insert 'any holding period requirement of subsection (g)(2)(A)'.

**Verification trail.**

- Found by: Claude agent with grep.
- Quotations: verified verbatim against the official text.
- Adversarial review: passed with caveats (the 'requirements similar to' wording may allow a functional reading).
- Savant absence check (entire Code in context): **DEFECT_CONFIRMED**. The quoted text is accurate: section 1202(h)(2)(C) conditions a partnership's in-kind distribution on 'requirements similar to the requirements of subsection (g)' being met 'at the time of the transfer (without regard to the 5-year holding period requirement).' After the 2025 amendment, section 1202(g)(2)(A) (like (b)(2) and (j)(1)(A)) requires that the entity have held the stock 'for at least 3 years (more than 5 years in the case of stock acquired on or before the applicable date)', so the holding-period requirement for post-enactment stock is 3 years, which the parenthetical does not waive. Because (h) therefore does not apply to a distribution of stock held less than 3 years, the partner's receipt is not covered by the 'except as provided in subsections (f) and (h)' exception in (c)(1)(B), and the stock is not QSBS in the partner's hands. No transition rule, coordination provision, or definition elsewhere in the Code addresses this mismatch: section 1045(b)(5) merely incorporates 1202(h), section 1202(a)(6) merely defines the applicable date and acquisition date, and section 1202(k) contains only general regulatory authority. The pattern of conforming (b)(2), (g)(2)(A), and (j)(1)(A) to the dual 3-year/5-year rule while leaving (h)(2)(C) unchanged supports the conclusion that this is an oversight rather than a deliberate rule.
- Prior publication: not found in JCT JCS-1-26 or NYSBA report 1537 (which addresses 1202(h)(2)(C) on other points); a May 2026 Tax Notes article on partnership-held QSBS may touch on it.

## 7. Selling the credit sidesteps the new recapture for payments to prohibited foreign entities (26 USC 50(a)(4))

**Provisions:** 26 USC 50(a)(4) — related: 26 USC 6418(a); 26 USC 6418(g)(3); 26 USC 7701(a)(51)(D)(i)(II); 26 USC 6417(e); 26 USC 48E(d)(6)(B)

**In plain English.** From 2027 the law recaptures a clean-electricity investment credit if the 'specified taxpayer' allowed the credit later pays a prohibited foreign entity under an effective-control agreement. When the credit has been sold under 6418, the buyer is the taxpayer allowed the credit but does not make the payment, and the project owner that makes it was not allowed the credit; 6418(g)(3) does not extend the rule to them.

**What the statute says (verbatim, official text):**

> means any taxpayer who has been allowed a credit under section 48E(a) for any taxable year beginning after the date which is 2 years after the date of enactment of this paragraph

> the transferee taxpayer specified in such election (and not the eligible taxpayer) shall be treated as the taxpayer for purposes of this title with respect to such credit (or such portion thereof)

**Why it is a defect.** The new 100% recapture applies only to an applicable payment 'made by a specified taxpayer' within 10 years after 'such taxpayer placed in service' the 48E property, and a specified taxpayer is one 'allowed a credit under section 48E(a)'. When the project owner sells its 48E credit under 6418, the transferee and not the owner is treated as the taxpayer with respect to the credit, so the owner, which placed the property in service and later pays a specified foreign entity under an effective-control O&M or licensing contract, was never 'allowed' the credit, and the transferee, which was allowed it, neither placed the property in service nor made the payment. Example: an owner places a $200m storage project in service in 2028, sells the $60m credit to a bank, and in 2030 signs an exclusive O&M contract with a Chinese-controlled firm: nobody owes the $60m recapture, whereas an owner that kept the credit, or a tax-exempt using 6417 (whose credit 6417(e) deems 'allowed'), would. The same Act renumbered the cross-reference in 6418(g)(3) but extended the transferee basis and notification rules only to dispositions and cessations, not to applicable payments, and 50(a)(5) shows applicable payments were meant to be fully integrated into recapture; the same gap arises for partnership-owned projects (partners are allowed the credit, the partnership makes the payment).

**Who is affected.** Projects financed through credit transfers, the dominant structure in the market: the anti-China recapture may not bite on its terms.

**Suggested technical correction.** Amend 50(a)(4)(C) to read “any taxpayer who has been allowed a credit under section 48E(a), or who placed in service property with respect to which such a credit was determined (including a credit transferred under section 6418 or allocated to partners or shareholders), for any taxable year beginning after ...”, and add “or an applicable payment described in paragraph (4) is made” to section 6418(g)(3)(B).

**Verification trail.**

- Found by: Claude agent with grep.
- Quotations: verified verbatim against the official text.
- Adversarial review: passed with caveats (regulations under 6418 allocate recapture to transferees generally).
- Savant absence check (entire Code in context): **DEFECT_CONFIRMED**. The cited text is accurately described: §50(a)(4)(C) keys the 100% recapture to a taxpayer that was allowed the §48E credit, and §6418(a) expressly treats the transferee, not the eligible owner, as the taxpayer for that credit. The recapture-notification rule in §6418(g)(3)(B) is limited to a disposition or other cessation of investment credit property, while §50(a)(5) separately lists applicable payments, indicating they are not automatically folded into that notice/recapture framework. Section 48E(d)(6) is a separate eligibility denial and does not impose recapture on a transferred credit. Section 6417(e), by contrast, expressly deems the credit allowed to the applicable entity, which highlights the absence of an equivalent rule for §6418 transfers. Nothing in the Code resolves the mismatch for a post-transfer applicable payment.
- Prior publication: not found; NYSBA report 1527 discusses a different timing gap in 50(a)(4).

## 8. A foreign-entity exception that can never apply (26 USC 7701(a)(52)(D)(iv)(II)(aa))

**Provisions:** 26 USC 7701(a)(52)(D)(iv)(II)(aa) — related: 26 USC 45Y(b)(1)(E) (material assistance); 26 USC 48E(b)(6); 26 USC 48E(c)(3); 26 USC 7701(a)(52)(D)(v)(I)

**In plain English.** The 'material assistance' rules exempt property covered by binding contracts entered into before June 16, 2025 if construction of the facility began before August 1, 2025. But the material-assistance rules in 45Y and 48E apply only to facilities whose construction begins after December 31, 2025. A facility cannot both begin construction before August 1, 2025 and after December 31, 2025, so the exception is empty for those credits.

**What the statute says (verbatim, official text):**

> placed into service before January 1, 2030 (or, in the case of an applicable facility, as defined in section 45Y(d)(4)(B), before January 1, 2028) in a facility the construction of which began before August 1, 2025, or

> The term “qualified facility” shall not include any facility for which construction begins after December 31, 2025, if the construction of such facility includes any material assistance from a prohibited foreign entity (as defined in section 7701(a)(52)).

**Why it is a defect.** The existing-binding-contract election removes pre-June 16, 2025 contract costs from the material assistance cost ratio only for property placed in service 'in a facility the construction of which began before August 1, 2025'. But the material-assistance disqualifications for 45Y and 48E reach only facilities, interconnection property and energy storage whose construction begins after December 31, 2025 (45Y(b)(1)(E), 48E(b)(6), 48E(c)(3)). Any facility meeting item (aa) is therefore never subject to the cost-ratio test, and any facility subject to the test can never meet item (aa): the exception, including its special January 1, 2028 deadline for wind and solar 'applicable facilities', can never operate. Example: a developer signed a binding contract in May 2025 for $50m of inverters and transformers for a storage project that begins construction in March 2026; those costs must be counted in its ratio against the 55% storage threshold, although this is exactly the case the election describes. The anti-stockpiling directive in clause (v)(I) and the wind/solar parenthetical show Congress expected the exception to have effect.

**Who is affected.** Developers with pre-June 16, 2025 supply contracts for projects starting construction in 2026 or later: the grandfather Congress wrote does not reach them.

**Suggested technical correction.** In section 7701(a)(52)(D)(iv)(II)(aa), strike “began before August 1, 2025” and insert “began before [a date after December 31, 2025, such as January 1, 2027]”.

**Verification trail.**

- Found by: Claude agent with grep.
- Quotations: verified verbatim against the official text.
- Adversarial review: passed with caveats (the clause can still matter for components).
- Savant absence check (entire Code in context): **DEFECT_CONFIRMED**. The cited text does condition the election on property being placed in service in a facility whose construction began before August 1, 2025. For 45Y and 48E, material assistance is relevant only where construction begins after December 31, 2025, so any facility that can satisfy item (aa) is outside the cost-ratio restriction, and any facility inside it cannot satisfy item (aa). The (bb) branch is limited to constituent elements, materials, or subcomponents used in a product sold before the deadline, and 45X(c)(1)(C) merely adjusts that deadline; neither makes item (aa) operative for a manufactured product or eligible component placed in service in a post-2025 construction facility. Section 7701(a)(52)(J) only directs how beginning of construction is determined under existing IRS notices and does not override these dates. The parenthetical's express reference to an applicable facility under section 45Y(d)(4)(B) confirms that item (aa) was meant to reach these credits, but the dates make it inoperative.
- Prior publication: none found.

## 9. Card processors must report tips to workers but not to the IRS (26 USC 6050W(a)(3) vs (f)(2))

**Provisions:** 26 USC 6050W(a)(3) — related: 26 USC 6050W(f)(2); 26 USC 224(a); 26 USC 6722

**In plain English.** To support the new tips deduction, the 2025 law requires tip break-outs in payment-card and third-party network reporting. The return filed with the IRS must break out tips only for third-party settlement organizations, but the statement furnished to the worker must break them out for every payment settlement entity, including merchant acquirers. Workers can then deduct tips shown on a statement the IRS never receives.

**What the statute says (verbatim, official text):**

> in the case of a third party settlement organization, the portion of reportable payment transactions that have been reasonably designated by payors as cash tips

> the gross amount of the reportable payment transactions (including a separate accounting of any such amounts that have been reasonably designated by payors as cash tips and the occupation described in section 224(d)(1) of the person receiving such tips)

**Why it is a defect.** The return to the IRS must break out tips only 'in the case of a third party settlement organization'. The payee statement under (f)(2), however, must break out payor-designated tips for every payment settlement entity, including merchant acquiring entities that settle card transactions. A bank that settles $300,000 of card sales for a self-employed barber, including $40,000 of tips added on the card terminal, must report the $40,000 to the barber (with 6722 penalties if it does not) but not to the IRS. The barber can then deduct up to $25,000 under 224(a) with no matching data at the IRS. The return and the statement are drafted to be mirror images elsewhere in 6050W, so the mismatch looks inadvertent.

**Who is affected.** Merchant acquiring banks (penalty exposure for omitting the break-out) and the IRS (no matching data for tips deducted from card-processor statements).

**Suggested technical correction.** Amend section 6050W(a)(3) by striking 'in the case of a third party settlement organization, '.

**Verification trail.**

- Found by: Claude agent with grep.
- Quotations: verified verbatim against the official text.
- Adversarial review: passed with caveats.
- Savant absence check (entire Code in context): **DEFECT_CONFIRMED**. Section 6050W(a)(3) expressly limits the tip break-out on the return to the IRS to a third party settlement organization. Section 6050W(f)(2), by contrast, is applicable to every person required to make a return under subsection (a), and its text requires the payee statement to include a separate accounting of any amounts reasonably designated by payors as cash tips and the recipient’s occupation. Section 224(a) then treats tips included on a 6050W(f)(2) statement as qualified tips, and section 6722 can apply to an omission of required statement information. No provision in the Code expressly limits the (f)(2) parenthetical to third party settlement organizations, and the regulatory authority in 6050W(g) does not address the mismatch.
- Prior publication: none found.

## 10. 100% bonus depreciation for sound recordings that section 168 says it does not cover (26 USC 168(k)(2)(A)(i)(VI) vs 168(f)(4))

**Provisions:** 26 USC 168(k)(2)(A)(i)(VI) — related: 26 USC 168(f)(4); 26 USC 181(h)

**In plain English.** The 2025 law added qualified sound recording productions to the property eligible for 100% bonus depreciation in section 168(k). But section 168(f)(4) still provides that section 168 does not apply to sound recordings, and no exception for the new clause was added. One part of section 168 grants a benefit that another part of the same section says cannot exist.

**What the statute says (verbatim, official text):**

> which is a qualified sound recording production (as defined in subsection (f) of section 181) for which a deduction would have been allowable under section 181 without regard to subsections (a)(2) and (h) of such section or this subsection

> Sound recordings Any works which result from the fixation of a series of musical, spoken, or other sounds, regardless of the nature of the material (such as discs, tapes, or other phonorecordings) in which such sounds are embodied.

**Why it is a defect.** Section 168(f) says the section does not apply to sound recordings, and section 168(k) is part of section 168. The new clause therefore purports to give 100 percent bonus depreciation to qualified sound recording production while an express exclusion still bars it from the whole section; no exception for (k)(2)(A)(i)(VI) was added to (f)(4). After section 181 terminates for productions commencing after 2025, a $100,000 sound recording placed in service in 2026 would get neither the section 181 expense election nor the section 168(k) allowance, only ordinary section 167 depreciation.

**Who is affected.** Record producers and music investors planning around the new expensing rule: on the text, the exclusion in 168(f)(4) arguably still controls until Treasury or Congress reconciles the two.

**Suggested technical correction.** Add an exception to section 168(f)(4) for property described in section 168(k)(2)(A)(i)(VI).

**Verification trail.**

- Found by: Savant whole-Code sweep.
- Quotations: verified verbatim against the official text.
- Adversarial review: passed with caveats (a court could read the specific new grant as overriding the general exclusion).
- Savant absence check (entire Code in context): **DEFECT_CONFIRMED**. The cited text is accurate: section 168(f)(4) excludes sound recordings from the entire section, while section 168(k)(2)(A)(i)(VI) includes qualified sound recording production in the bonus-depreciation definition. The main clause's 'without regard to ... (h)' neutralizes only the section 181 termination rule, not the section 168(f)(4) exclusion. No provision in the Code expressly coordinates these clauses or creates an exception to section 168(f)(4) for section 168(k)(2)(A)(i)(VI). Thus, after section 181 terminates for productions commencing after 2025, the property can satisfy the hypothetical section 181 test but still be barred from section 168(k), leaving only ordinary section 167 depreciation.
- Prior publication: none found; the JCT explanation describes both rules without addressing the conflict.

## 11. New penalty on false supplier certifications cannot bite when the credit is paid out in cash (26 USC 6695B(a)(3))

**Provisions:** 26 USC 6695B(a)(3) — related: 26 USC 6417(a), (d)(1)(D), (d)(6) and (e); 26 USC 6662(m); 26 USC 6662(d)(2); 26 USC 7701(a)(52)(D)(iii)

**In plain English.** The 2025 law created a penalty for suppliers who misstate the foreign-content certifications that clean-energy credit claimants rely on. The penalty applies only if the misstatement causes an 'understatement' of income tax under section 6662(d)(2). Tax-exempt entities and manufacturers that take the credit as a direct payment under section 6417 receive an excessive payment, not an understatement, so the penalty has nothing to attach to.

**What the statute says (verbatim, official text):**

> resulted in the disallowance of an applicable energy credit (as defined in section 6662(m)(2)) and an understatement of income tax (within the meaning of section 6662(d)(2)) for the taxable year

> In the case of an applicable entity which made an election under subsection (a) with respect to an applicable credit for which there is a disallowance described in section 6662(m)(2), subparagraph (A) shall apply with respect to any excessive payment

**Why it is a defect.** The new supplier-certification penalty (and the reduced 1% substantial-understatement threshold in 6662(m)) is triggered only by an 'understatement of income tax' under 6662(d)(2), which is computed on tax shown on the return. When the buyer takes its 45X, 45Y or 48E credit by elective payment, the credit becomes 'a payment against the tax' and is reduced to zero (6417(a), (e)); an overstated material-assistance cost ratio then produces an 'excessive payment' under 6417(d)(6), never an understatement. Example: a supplier falsely certifies that $40m of battery cells were not made by a prohibited foreign entity; a municipal utility (or a taxable 45X manufacturer that elected direct pay under 6417(d)(1)(D)) receives a $30m payment that is later disallowed: no 6695B penalty can be imposed on the supplier, whereas the identical false certification given to a taxable buyer that claims the credit triggers 6695B and 6662(m). 6417(d)(6)(D), enacted by the same Act, expressly contemplates 6662(m)(2) disallowances for elective-payment entities, showing Congress meant the new penalty regime to reach them.

**Who is affected.** Suppliers certifying to direct-pay claimants (public power, cooperatives, tax-exempts, direct-pay manufacturers) face no 6695B penalty for false certifications on the literal text.

**Suggested technical correction.** In section 6695B(a)(3), insert “or an excessive payment (within the meaning of section 6417(d)(6)(C))” after “an understatement of income tax (within the meaning of section 6662(d)(2))”, and measure the threshold by reference to the sum of the two.

**Verification trail.**

- Found by: Claude agent with grep; independently also by a second Claude agent on a different block.
- Quotations: verified verbatim against the official text.
- Adversarial review: passed with caveats.
- Savant absence check (entire Code in context): **DEFECT_CONFIRMED**. Section 6695B(a)(3) requires both a section 6662(m)(2) disallowance and an "understatement of income tax" as defined in section 6662(d)(2). When an applicable entity elects elective payment, section 6417(a) treats the credit as a payment against tax, and section 6417(e) reduces the credit to zero and deems it allowed for other purposes. The only provision connecting a section 6662(m)(2) disallowance to elective payment is section 6417(d)(6)(D), and it directs the excessive-payment tax under section 6417(d)(6)(A); it does not create an understatement or make section 6695B applicable. Although section 6417(d)(6)(A) increases chapter 1 tax for the determination year, no provision treats that increase as the understatement "within the meaning of section 6662(d)(2)" required by section 6695B(a)(3). Nothing else in the Code coordinates section 6695B with section 6417.
- Prior publication: none found.

## 12. A year with no credit amount for some carbon-capture projects (26 USC 45Q(b)(1)(A))

**Provisions:** 26 USC 45Q(b)(1)(A) — related: 26 USC 45Q(a)(3); 26 USC 45Q(h)(1); Pub. L. 119-21, sec. 70522(d)(2) (effective date)

**In plain English.** The 2025 rewrite of the carbon-capture credit amounts applies to equipment placed in service after July 4, 2025, but the new rate table only covers taxable years beginning after 2024. A fiscal-year taxpayer whose taxable year began in 2024 and who places equipment in service between July and the end of that year has no statutory dollar amount for that year; the old text covered years beginning after 2016.

**What the statute says (verbatim, official text):**

> for any taxable year beginning in a calendar year after 2024 and before 2027, $17, and

**Why it is a defect.** The 2025 rewrite of 45Q(b)(1)(A) applies (under the uncodified effective date in sec. 70522(d)(2)) to facilities or equipment placed in service after July 4, 2025, and it states the base amount only for taxable years beginning in a calendar year after 2024 (prior text covered taxable years beginning after 2016). A fiscal-year taxpayer whose taxable year began, for example, October 1, 2024 and which places new carbon capture equipment in service between July 5 and September 30, 2025 is governed by the amended text, but no applicable dollar amount exists for a taxable year beginning in calendar 2024, so its section 45Q(a)(3) credit for that year is zero (e.g., 100,000 tons at $85 with the wage bonus = $8.5m lost). The continuous year coverage of the provision before and after the amendment shows no gap was intended.

**Who is affected.** Fiscal-year carbon-capture operators placing equipment in service in the second half of 2025; an alternative election in 45Q(b)(3) may mitigate.

**Suggested technical correction.** In section 45Q(b)(1)(A)(i), strike “after 2024” and insert “after 2016”.

**Verification trail.**

- Found by: Claude agent with grep; independently also by Savant whole-Code sweep (independently).
- Quotations: verified verbatim against the official text.
- Adversarial review: passed with caveats.
- Savant absence check (entire Code in context): **DEFECT_CONFIRMED**. The quoted text is accurate: section 45Q(b)(1)(A) supplies an amount only for taxable years beginning after 2024 (and before 2027) or after 2026. A taxable year beginning October 1, 2024, is in neither category, and section 45Q(a)(3) takes its rate from that same subsection. Section 15 does not fill the gap because it is limited to changes in a 'rate of tax imposed by this chapter' and does not provide an amount for a credit. No other provision in the Code supplies a 2024 applicable dollar amount or a transition rule for this case.
- Prior publication: none found.

## 13. Wind components made in 2027 and sold later keep the credit with no foreign-entity test (26 USC 45X(b)(3)(D))

**Provisions:** 26 USC 45X(b)(3)(D) — related: 26 USC 7701(a)(52)(A)(ii) and (C)(i)(II); 26 USC 45X(c)(1)(C); 26 USC 45X(b)(3)(A)

**In plain English.** The 2025 law ends the manufacturing credit for wind components only if they are both produced and sold after 2027. A component produced in 2027 and sold in 2028 or later still earns the credit. The foreign-entity 'material assistance' thresholds for wind components are set only for sales in 2026 and 2027, so those later sales face no foreign-entity test at all.

**What the statute says (verbatim, official text):**

> This section shall not apply to any wind energy component produced and sold after December 31, 2027.

> in the case of any wind energy component (as such term is defined in section 45X(c)(4)(A)) which is sold—

**Why it is a defect.** The wind termination applies only to components 'produced and sold' after 2027, so a blade, nacelle, tower, offshore foundation or offshore wind vessel produced in 2027 and sold in 2028-2032 is not terminated (full credit through 2029, then the general 75/50/25% phase-out). At the same time the prohibited-foreign-entity material-assistance rule imported by 45X(c)(1)(C) supplies a threshold for wind components only if 'sold' during calendar 2026 (85%) or 2027 (90%); for a sale in 2028 or later there is no 'threshold percentage applicable under subparagraph (C)', so no cost ratio can be 'less than' it and the component can never contain material assistance. Example: nacelles for 3.5 MW turbines produced in December 2027 and sold in March 2028 earn $175,000 each (5 cents x 3,500,000 W) even if all their direct material costs come from a prohibited foreign entity, while the same nacelle sold in December 2027 needed a 90% non-PFE ratio; a related offshore wind vessel finished in 2027 and sold in 2028 earns 10% of its price with no PFE test. The threshold table stopping at 2027 shows the drafters assumed no wind component would be creditable after 2027, so both the stockpiling route and the PFE escape are unintended.

**Who is affected.** Wind component manufacturers with 2027 inventory: credit remains available on later sales without the foreign-content limits Congress imposed on other years.

**Suggested technical correction.** In section 45X(b)(3)(D), strike “produced and sold after December 31, 2027” and insert “produced after December 31, 2027, or sold after December 31, 2027”.

**Verification trail.**

- Found by: Claude agent with grep.
- Quotations: verified verbatim against the official text.
- Adversarial review: passed with caveats.
- Savant absence check (entire Code in context): **DEFECT_CONFIRMED**. The quoted termination clause does say what the claim says: it applies only where the component is both produced and sold after December 31, 2027, so a 2027 production with a 2028 sale escapes it, and 45X(b)(3)(A) then only scales the amount down after 2029. The material-assistance rule in 7701(a)(52)(A)(ii) is triggered solely when the cost ratio is 'less than the threshold percentage applicable under subparagraph (C)', and 7701(a)(52)(C)(i)(II) supplies wind-component percentages only for 2026 and 2027 sales (unlike the solar, inverter, battery and critical mineral entries, which have tail entries for later years or a Secretarial adjustment under (C)(ii)); no other provision supplies a wind threshold for 2028 and later. 45X(c)(1)(C) merely imports 7701(a)(52) with a substituted date and does not add a threshold, and 45X(d)(4) addresses only the taxpayer's own status, not the supply chain. The internal structure corroborates the claim: the table's wind entries stopping at 2027 imply the drafters assumed no wind component would be sold after 2027, an assumption the 'produced and sold' wording does not enforce. Hence both the stockpiling route and the escape from the prohibited-foreign-entity test (including for related offshore wind vessels under 45X(b)(1)(F)(i)) follow from the text as enacted.
- Prior publication: none found; JCT describes both schedules without the overlap.
