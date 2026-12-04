# Tutor notes (answer keys)

> **Learner: don't read this before you've finished a chunk.** It holds the answers. Reading it first turns retrieval practice into rereading, which feels like learning but mostly isn't (see [method.md](method.md)).

**Source.** The official transcript is on the YC page. To fetch it, run `python3 tools/fetch_transcript.py`. Transcript quirks:
- "Panacey" / "Panacy" means Panacea.
- "the General Legal Team" means the company General Legal.
- "PL" means P&L.

**Each chunk below has:**
- **Talk:** what Warren says, with short quotes.
- **Mechanism:** why it's true. This is tutor elaboration unless quoted.
- **Probe:** likely misconceptions.
- **Links:** connections to other chunks.
- **Seeds:** starting points for questions. Write new wording each time and log it in progress.md.

## Deep structure (for Connect questions and the capstone)
Every rule in the talk follows from five mechanisms. Don't hand these over: in the capstone the learner builds their own map first, then compares.
- **M1: Sell the outcome and capture the labor budget.** The budgets are bigger, already allocated, and need no behavior change. Chunks 1, 2, 11.
- **M2: Trust in the output is the product.** Customers buy results so they don't have to check them. Chunks 2, 4, 6, 8.
- **M3: Margin comes from automation replacing labor over time** ("AI operating leverage"). Chunks 3, 5, 9, 10, 11, 12, 13.
- **M4: Defensibility must grow as models improve.** Chunks 3, 4, 5, 6.
- **M5: The operation is the product.** Chunks 6, 7, 8, 9, 14.

---

## 1. What is an AI-native services company? (0:00–1:01)
**Talk.**
- The thesis: "Some of the biggest companies of the next decade won't be software businesses at all. They'll be services companies like insurance carriers and law firms, rebuilt from scratch, with AI doing most of the work."
- The markets are "trillions of dollars in size": tax, audit, insurance, law, parts of healthcare.
- Why now: models "unlocked this new type of business where companies provide the outcome to the customer versus build a copilot that the customer uses internally."
- These companies "look and feel different than most startups."
- The playbook is for founders starting from scratch, not people already running a business. "We're still early."

**Mechanism.**
- **Budget.** A copilot competes for the customer's software budget. An outcome competes for the labor and services budget, which is far larger; later in the talk it's put at "two to three times bigger than software."
- **Value capture.** Sell a tool and the efficiency gain goes to the customer. If the customer bills hourly, a 3× speed-up can even cut their revenue, so they may resist it. Sell the outcome and the efficiency gain becomes *your* margin (see 11 and 13).
- **Control.** Owning the whole workflow lets you redesign and automate it end to end, instead of fitting into the customer's process.
- **Why now.** Models can now do most of the reading, drafting and checking in knowledge work, with humans covering judgment.
- **The cost.** You take on delivery, liability, people and operations, and you start with lower margins than software. That is what "look and feel different" means.

**Probe.**
- (a) "It's an AI agency that builds AI for clients." No: it delivers the finished service itself, such as the tax return or the FDA submission.
- (b) "It's SaaS with a services layer." No: the outcome is the product.
- (c) "Copilots are bad." The talk doesn't claim that; it's about where the biggest opportunity lies.
- (d) "The market is bigger because AI is cheaper." No: it's bigger because it's the services spend.

**Prequestion answer.**
- The answer is B, the AI-native firm, for the reasons above.
- An answer of A that cites software margins is a reasonable guess: that's exactly the trade-off chunk 13 resolves.

**Seeds.**
- Explain: why is selling the outcome a bigger opportunity than selling a copilot?
- Apply: classify four cases:
  - a patent-drafting tool sold to law firms
  - a firm that files patents at a fixed price
  - an HR chatbot
  - an AI-native bookkeeping firm
- Discriminate: what risk does the outcome model take on that the copilot model avoids?

## 2. Market trait 1: "low trust" (~1:01–1:55)
**Talk.**
- The usual advice still holds: pick a market you can love for a decade or more. "If you don't love some combination of the customers or the market or the technical problem, you're not gonna make it."
- Then come the four new traits. Trait 1 is low trust: "the work is already outsourced and the customer cares about the final product, not how they got there."
- "You're displacing a vendor… you're not changing behavior. You're showing up where the budget already lives and doing the work."

**Mechanism.**
- New products are hard to sell for two main reasons: people have to change how they work, and someone has to create a budget for it.
- Work that is already outsourced removes both. There's a vendor to replace and a line item to take over.
- Because the customer judges the deliverable rather than the process, you can produce it however you like, with AI, without asking them to trust or even understand the AI.
- So "low trust" means little trust is needed in your *process*.

**Probe.**
- The name is misleading. It doesn't mean customers distrust vendors, and it doesn't mean the work is low-stakes.
- Save this twist for chunk 8: little trust is needed in the *process*, but a great deal is needed in the *output*.

**Links.** M1, M2. Contrast with chunk 1: a copilot asks the customer to change behavior.

**Seeds.**
- Explain: why is already-outsourced work easier to win?
- Apply: which of these fit?
  - mid-size companies' tax returns, usually outsourced to CPA firms
  - a hospital's in-house clinical decisions
  - claims handling outsourced to third-party administrators
  - a CEO's strategy work
- Discriminate:
  - In a market where half the customers outsource and half do the work in-house, who do you target first, and why?
  - What changes when the customer *does* care how the work is done, for example because they need audit trails, or because the named partner is the product?

## 3. Market traits 2 and 3 (~1:55–2:30)
**Talk.**
- Trait 2, low judgment at the task level: "If you can break the work into pieces and every piece needs a human exercising actual judgment, you can't really scale. You need most of the steps to be automatable with judgment focused in a few places."
- Trait 3, high intelligence threshold: "This sounds contradictory, but actually it isn't. The overall work has to be hard. Hard enough that models plus humans are needed to actually deliver an outcome the customer accepts."

**Mechanism.** The two traits sit at different levels.
- **Trait 2 is about the steps.** Margin depends on how many steps can be automated and how much human time is left at the judgment points. If every step needs judgment, human hours per unit stay flat and revenue grows only with headcount (see 9 and 13).
- **Trait 3 is about the whole job.** If the job were easy, a model alone could do it, or the customer could with a chatbot. Then nobody pays services prices, and better models wipe you out (see 5).
- **The sweet spot** is work that is hard as a whole (many steps, domain rules, edge cases, accountability) but routine step by step, apart from a few judgment points.

**Example.** A business tax return:
- Collecting documents, extracting figures, categorizing and filling in forms are routine.
- Judgment sits in a few places: ambiguous deductions, choice of entity, risk positions, and sign-off.
- So the job is hard overall but can be broken down.

**The grid** (judgment per step × difficulty of the whole job):
- Low judgment, low threshold: models commoditize it. Examples: generic blog posts, simple data entry.
- High judgment, high threshold: it can't scale. Examples: bet-the-company litigation strategy, M&A negotiation.
- Low judgment per step, high threshold: the sweet spot.
- High judgment, low threshold: rare, and not a business.

**Probe.**
- "High intelligence threshold" doesn't mean the work needs geniuses.
- "Low judgment" doesn't mean low-value work.
- Seeing the two traits as contradictory means missing that they describe different levels.

**Seeds.**
- Explain: why don't the two traits contradict each other?
- Apply: place four jobs on the grid.
- Discriminate: a founder says "our service is so hard every step needs a senior expert; that's our moat." What does the talk imply?

## 4. Market trait 4, and where YC is looking (~2:30–3:25)
**Talk.**
- "Regulation can actually be good. Regulated industries have higher expectations and legal accountability that raises the bar and the moat for founders."
- Panacea (a YC company) provides FDA regulatory services for biotech and medtech companies. It hires experienced FDA consultants and pairs them "with an AI platform to deliver faster, higher quality FDA approvals."
- Known good fits: tax, audit, insurance, mortgages, parts of healthcare, parts of logistics. "Plenty more markets nobody has touched yet. Don't hold yourself to the obvious ones or what people talk about on X."

**Mechanism.**
- A higher bar keeps out competitors who can't meet it. That is the moat.
- Legal accountability means a licensed human has to stand behind the work. That makes the human in the loop a required, valued part of the product rather than pure cost.
- It also keeps model providers from selling the outcome directly (see 5).
- Regulated customers fear errors more than they value savings, so they pay for quality and reward consistency (see 8 and 11).

**Boundary.** Regulation hurts when:
- complying costs you more than it costs your competitors
- it slows sales too much
- the rules forbid the AI use
- licenses take years to get (see 14: the one good reason to buy)

**Probe.**
- "Regulation is good because the market is protected." The talk's reason is different: the higher bar plus accountability.
- "Avoid regulated markets because AI can't be used there." The talk says the opposite.

**Seeds.**
- Explain: why can regulation help?
- Apply: compare unregulated social-media copywriting with licensed customs brokerage on all four traits.
- Discriminate: when does regulation hurt?

## 5. The Sam Altman test, and two honesty checks (~3:25–4:35)
**Talk.**
- The test: "As the models get better, does your service get stronger, or does the model itself commoditize you? You wanna be in the first camp."
- Be careful with "anything involving equipment and on-site labor. The software margin math doesn't apply when you own and operate physical things." These can be good businesses, but "leave this area to the robotics founders."
- The honesty check: "Are you using humans because the work genuinely needs judgment, or are you compensating for product gaps?" Don't paper over "product shortcomings with actual humans." Still, there are "great, massive technology businesses to be built with humans in the loop."

**Mechanism.**
- **Passing the test.** Better models should cut your costs, because more steps get automated. Meanwhile, what the customer pays for stays out of the model's reach: accountability, licenses, domain process, data, relationships and consistent delivery.
- **Failing the test.** If what you sell is mostly model capability, each new release lets customers or cheaper rivals do it themselves.
- **Physical work** has a cost floor that AI can't remove (trucks, travel, equipment, materials), so margins can't approach software's.
- **Humans covering product gaps** are a cost that should be shrinking. If it isn't, you're a services firm calling itself tech.

**Diagnostics for the honesty check.**
- Is human time per unit falling?
- Do humans keep fixing the same errors (a product gap), or do they make real discretionary calls that customers or regulators require (judgment)?
- Would a better model remove their job?

**Probe.** "Humans in the loop means failure." No: the talk explicitly endorses humans where the judgment is real.

**Links.** M3, M4. Also trait 3 (the threshold) and chunk 9.

**Seeds.**
- Explain: what is the test?
- Apply: SEO blog posts for small businesses vs. FDA 510(k) submissions.
- Discriminate: 40 reviewers check every output of an AI translation service. Is that judgment or a crutch, and how could you tell?

## 6. The founding team (4:35–5:28)
**Talk.**
- Build with people you've worked with. If you're solo, ask the best people you've ever worked with.
- **Domain fluency.** "Direct experience is best, but learned is actually okay. You're selling to skeptical buyers and often regulated spaces. You have to bleed credibility."
- **Model fluency.** "Know what frontier models can do today and design the product to ride the curve as they get better… People underestimate this."
- **Operational rigor.** "Variance, throughput, cycle times, SOPs… you are fundamentally running an operation… enjoy it, or at least… respect it. The product is an operation."
- **Example: General Legal**, an AI-native law firm YC backed.
  - The founders combine law-firm experience (Cooley, Fenwick) with years of technical leadership at Casetext.
  - They "think deeply about throughput and how they staff their firm."
  - They use shift work "to reduce cycle times and attract the best lawyers."

**Mechanism: each missing trait causes a specific failure.**
- **No domain fluency:** you can't sell to skeptical, regulated buyers, can't tell where judgment really sits, and can't catch errors.
- **No model fluency:** humans do work models could do, the product is built for last year's models, you fail the Sam Altman test, and COGS doesn't fall.
- **No operational rigor:** output varies, turnaround slips, bottlenecks build up, and delivery can't scale.

**Shift work** (tutor inference; the talk doesn't explain it):
- More hours of coverage per day means work waits less in queues, so turnaround drops even though each lawyer works normal hours.
- Predictable shifts also compare well with BigLaw's always-on hours, which helps hiring.

**Probe.**
- "Model fluency means being able to use ChatGPT." No: it means designing for where models will be.
- "Ops is boring admin." No: it *is* the product.

**Seeds.**
- Explain: why does each trait matter more here than in SaaS?
- Apply: two ex-big-tech ML engineers start an AI-native claims firm with no insurance background. What are the gaps, and how would they fix them?
- Discriminate: the talk says learned domain fluency is "actually okay." When would learned *not* be enough?

## 7. The human is the interface; build for the bottleneck (5:28–6:19)
**Talk.**
- "The setup is the opposite of most software. The human is the interface of the customer, not the product. The product helps the human scale their work nonlinearly."
- "Apply an operations mindset. Find the bottlenecks and build for the bottlenecks. Throughput and cycle time are now product metrics. Track them like you would daily active users."

**Mechanism.**
- In SaaS, the customer uses your software. In AI services, the customer deals with your people and receives deliverables; your software is the internal tool your operators use.
- So success isn't usage. It's how many units go out (throughput), how fast (cycle time), and at what cost and quality.
- A pipeline goes only as fast as its slowest step. This is the theory of constraints (Goldratt, *The Goal*, 1984; tutor elaboration). Speeding up any other step changes nothing.
- So the product roadmap is a sequence of bottleneck removals.

**Definitions.**
- Throughput: completed units per period.
- Cycle time: time from request to delivery, including waiting.
- Little's law: work in progress = throughput × cycle time.

**Probe.**
- Building the flashiest AI feature instead of attacking the constraint.
- Treating logins or usage of internal tools as success.

**Seeds.**
- Explain: why does the inverted setup change the metrics?
- Apply: intake handles 200 a day, AI extraction 500, human review 40, filing 300. What's the throughput, and what should you build next?
- Discriminate: should you raise extraction accuracy from 95% to 98%, or build a review tool that cuts review time by 30%? It depends on which raises throughput at the review bottleneck: better extraction helps only insofar as it cuts review and rework time.

## 8. Variance is the existential problem (6:19–~6:40)
**Talk.** "Non-uniform outputs from your actual service. Customers will fire you for variance faster than they will fire you for being a bit slower or a bit more expensive than the incumbents. They need to trust the output. Inconsistency destroys trust, which causes churn."

**Mechanism.**
- Customers outsource so they don't have to do or check the work (trait 1).
- If quality varies, they have to check everything, and the point of outsourcing disappears. A slower or pricier but reliable incumbent wins.
- In regulated work, errors are lopsided: one bad filing can cost more than a year of savings.
- LLM outputs are probabilistic. A new AI vendor also faces skeptical buyers who read any error as proof they were right (see 6, "bleed credibility").

**Controls** (tutor elaboration):
- SOPs and checklists
- evals and regression tests
- confidence thresholds that route uncertain cases to humans
- QA sampling
- tracking error rates over time (statistical process control: reduce variation, after Shewhart and Deming)

**Boundary.**
- What kills you is variance in what the customer *receives*. Variation caught by internal QA before delivery isn't customer-facing, but it costs rework, which shows up in COGS.
- Variance in speed matters less for non-urgent work than variance in quality does for compliance work.

**Links.** M2. The twist from trait 1: little trust is needed in the process, a lot in the output.

**Seeds.**
- Explain: why does inconsistency get you fired faster than being slower or pricier?
- Apply: given two vendors' turnaround and accuracy distributions, which one does a CFO keep?
- Discriminate: is all variance bad?

## 9. Humans must scale nonlinearly (~6:40–7:08)
**Talk.**
- "Humans in the loop should scale nonlinearly. If revenue scales just in line with the number of humans you add, you'll have major problems."
- "The humans in the loop also need to enjoy the software. They are your users."
- "It's okay to do things that don't scale at the very beginning, but eventually you really do need to scale. Automating the process is the product."

**Mechanism.**
- If revenue grows in step with headcount, the cost structure is a traditional services firm's, and so are the margins (about 30%; see 13).
- Nonlinear means each doubling of volume needs far less than a doubling of people.
- Measure it with human minutes per unit and revenue per operator, tracked over time.
- Your operators are your users. If they hate the tool, they work around it, which adds variance and cuts throughput. Good tooling also helps hiring (see General Legal).
- "Do things that don't scale" (Paul Graham's 2013 essay) is fine early on, for learning. But the trend has to bend.

**Probe.**
- "Nonlinear means fewer humans than competitors." No: it's about how fast headcount grows relative to volume over time.
- Reading "do things that don't scale" as permission to stay manual.

**Seeds.**
- Explain: why is linear scaling fatal here?
- Apply: diagnose two sequences (people / units per quarter):
  - 10/1,000 → 15/1,500 → 22/2,200
  - 10/1,000 → 12/2,000 → 14/4,000
- Discriminate: how do "do things that don't scale" and "humans must scale nonlinearly" fit together?

## 10. The early demand trap (7:08–7:53)
**Talk.**
- "It's easy to sign up a lot of pilot customers when you're just starting out and have nothing, but it can quickly overwhelm your ability to serve them and you won't be able to build the product to scale. You'll be stuck using humans. It is a literal trap."
- "Cap your first pilot customers to a small handful."
- "Sell outcomes, not seats or tokens. The pilot is the product."
- "Don't try and standardize too early. Use those pilots to learn. Find the spots where AI gives you unique leverage versus spots where you're just automating something obvious. Build the product accordingly and do it fast."

**Mechanism.**
- **Demand is easy** because you're replacing an existing vendor from an existing budget, often cheaper and faster (trait 1).
- **But every customer must actually be served.** With an immature product, that means people.
- **The spiral:**
  - Founders and engineers get pulled into delivery and hiring, so nothing gets automated.
  - So you hire more people, and become a traditional services firm with services margins.
  - More customers also means more variance.
- **Contrast with SaaS.** An extra early SaaS customer costs almost nothing to serve and brings feedback. In services, each one has a real delivery cost.
- **"The pilot is the product."** A pilot isn't a demo; it's real delivery. Its job is to show where AI gives unique leverage.

**Tension to probe.** "Don't standardize too early" seems to clash with "variance is existential."
- Resolution: keep the *output* consistent for the customer, but don't freeze the *process* and the offer before you've learned where automation pays.

**Seeds.**
- Explain: why is early demand a trap here but not in SaaS?
- Apply: four pilots are running, 15 more customers want to sign, and the product automates 40% of the work. What do you do?
- Discriminate: resolve the tension above.

## 11. Pricing against the cost of labor (7:53–8:41)
**Talk.**
- "You're not competing with other software providers, you're competing directly with the cost of labor, internal or outsourced."
- **Per-unit pricing** (per return, per claim, per loan) is "the cleanest… easiest to explain."
- **Outcome-based pricing** "aligns incentives beautifully, but it can be harder for you to forecast."
- Panacea "prices on the completed consultant study versus hourly, which is the norm in the industry."
- **Avoid** cost-plus ("caps your upside permanently") and "straight line undercutting" ("makes your work seem cheap and potentially low quality"). "Price on value."

**Mechanism.**
- **The reference point** is what the work costs today in people.
- **Cost-plus** ties your price to your cost. As AI lowers your cost, your price falls and the customer gets all the gains: your margin percentage never grows, and profit per unit shrinks.
- **Hourly billing** is worse: the faster you get, the less you earn.
- **Value pricing** anchors on the labor alternative, so falling costs widen the margin. This is how AI operating leverage reaches the P&L (see 13).
- **Undercutting backfires** because buyers of legal, tax and regulatory work can't easily judge quality, so they read price as a signal. A big discount looks like corner-cutting, anchors you low, and invites price wars.

**Worked example.**
- The incumbent charges 10 hours × $300 = $3,000 per study. Your cost is $600.
- Cost-plus at 50% gives $900. That signals cheapness and leaves $2,100 on the table.
- A value price of $2,400 gives a 75% margin.
- If your cost falls to $300: cost-plus drops to $450, and profit per unit halves from $300 to $150. The value price stays $2,400, and the margin rises to 87.5%.

**Per-unit vs. outcome-based.**
- Per-unit pays per piece of work, whatever the result. Revenue is predictable, and you carry the cost risk.
- Outcome-based pays on results, such as an approval granted or money recovered. Incentives line up, but revenue depends on outcomes and timing you don't control.

**Seeds.**
- Explain: why does cost-plus cap upside *specifically* in AI services?
- Apply: design pricing for an AI-native subrogation (claims recovery) firm, or a mortgage processing firm.
- Discriminate: when is outcome-based pricing a bad idea?

## 12. Reading the P&L (8:41–~10:00)
**Talk.**
- **Structure.** Revenue − COGS = gross profit. Gross profit − OpEx = operating income. Operating income − taxes and interest = net income.
- **Revenue.** "You will be able to sign contracts. Can you deliver on them repeatedly?" Eventually you want smooth, predictable growth; early on, revenue will be "spiky." That's okay.
- **COGS.** "Obsess over this from day one."
  - It has three parts: model costs, hosting costs, and humans in the loop. "All three of them need a number, a trend line, and someone who owns them."
  - "Be deeply suspicious of zero margin or negative margin pilots. They're fine to learn from, but it's really dangerous to get hooked on those."
- **OpEx.** R&D, sales, and G&A (finance, legal, exec salaries).
- **Operating income.** "You will be judged on your operating income in these businesses faster than you might expect."
- **Net income** is "less important in the medium term."

**Mechanism.**
- COGS is where the humans doing the work sit, so it's the line AI is meant to shrink.
- Humans in the loop belong in COGS because their cost grows with each unit delivered. R&D (in OpEx) is the investment that shrinks COGS.
- Putting delivery staff in OpEx makes gross margin look like software's. That's a classic way to fool yourself and investors.
- Zero- or negative-margin pilots can hide that people are doing all the work. Scale them and every new customer deepens the losses (see 10).
- Why you're judged on operating income sooner (tutor inference): with services-level gross margins, there's less room for SaaS-style "grow now, profit later," so investors want evidence that the model converges.

**Worked P&L** (one month):

| Line | Amount |
|---|---|
| Revenue | $100k |
| COGS: model $8k + hosting $2k + humans $50k | $60k |
| **Gross profit** (40% gross margin) | $40k |
| OpEx: R&D $50k + sales $15k + G&A $10k | $75k |
| **Operating income** | −$35k |

**Seeds.**
- Explain: why do humans in the loop go in COGS, not OpEx?
- Apply: compute gross margin and operating income from a toy P&L, and pick the line to attack.
- Discriminate: is a 0%-margin pilot always bad?

## 13. AI operating leverage and the margin bet (~9:35, then ~10:00–10:27)
**Talk.**
- "The core bet here is the more the product is built, the lower the cogs, the better the gross margin. I call this AI operating leverage."
- "Traditional services firms top out around 30% margins. Pure software and agent companies have more margin, but often smaller TAMs."
- "The bet… is that AI operating leverage gets you closer to software margins, say 50% plus, on a market that's two to three times bigger than software. You don't need to be there right away… But the trajectory has to be believable."

**Mechanism.**
- As the product matures, COGS per unit falls: fewer human minutes per unit, and cheaper model calls. The value-based price holds, so gross margin widens.
- The money that buys this is R&D, a mostly fixed cost spread over growing volume, so operating margin widens too.
- That is classic operating leverage (more fixed cost and less variable cost, so profit grows faster than revenue), applied to AI: you're converting variable labor into a fixed product.
- **The prize:** services-sized markets with near-software margins.
- **"Believable"** means trend lines moving the right way over several periods: human minutes per unit, COGS per unit, and gross margin by cohort.

**Ambiguity to discuss** (extended-abstract material):
- The talk never says which "margins" it means. The COGS framing implies gross margin.
- But mature SaaS gross margins are typically around 70–80%, so "software margins, say 50% plus" is loose.
- This is a good critique point, not an error to drill.

**Seeds.**
- Explain: what is AI operating leverage, and where does it show in the P&L?
- Apply: given two companies' four-quarter trends, which trajectory is believable?
- Discriminate: company X has a 55% gross margin from day one, through cheap offshore labor. Company Y has 25%, but human minutes per unit fell 40% a quarter for three quarters. Which is the better AI-native bet?
  - Answer: Y. Its trajectory is driven by automation; X is labor arbitrage with a ceiling.

## 14. Don't buy your way in (10:27–11:22)
**Talk.**
- The temptation, "especially among founders with some operating background," is "to try and buy an existing services business. Add some AI on top, short circuit the revenue. This is generally a trap."
- One decent reason: "You need a regulatory moat fast. Insurance licensing, for example. But otherwise, this almost never works."
- "You just can't acquire a product market fit. Legacy service businesses… have different expectations on metrics, hiring, and performance. Adding AI on top of that doesn't immediately change any of those realities."
- Recap: "focus on the process as the product and the product as the process."

**Mechanism.**
- Bought revenue is tied to the old delivery model:
  - hourly pricing and existing service levels
  - staff hired and paid for billable labor
  - metrics like utilization, rather than throughput and automation
- The AI-native product doesn't exist yet, and management's time now goes to integration.
- It's the early demand trap at full size: many customers to serve before the product exists, so you're stuck with people.
- The exception buys a license, not an operation. When permission to operate takes years to get, buying a licensed entity can be the fast path.

**Seeds.**
- Explain: why can't product-market fit be acquired?
- Apply: a founder with a private-equity background proposes buying a 50-person accounting firm ($8M revenue) and "AI-transforming" it. Evaluate the plan.
- Discriminate: buying a license vs. buying an operation.

## 15. Capstone
1. **Map first** (generation): the learner draws the causal map of the whole playbook from memory, then compares it with M1–M5.
2. **Teach-back**: 3 minutes to a skeptical cofounder. Graded on causal links, not on listing rules.
3. **Transfer memo**: apply the playbook to a real market, ideally the learner's own. Each section must reach SOLO 3 or higher. Sections:
   - the four market traits
   - the Sam Altman test
   - team gaps
   - where judgment sits
   - the bottleneck
   - variance controls
   - pilot plan
   - pricing
   - the P&L today vs. in 24 months
   - build vs. buy
4. **Critique**: what's underspecified or debatable? Candidates:
   - which "margin" the talk means
   - the evidence is early, and comes from survivors
   - the "low trust" naming
   - liability for AI errors in regulated work
   - capping pilots vs. investor pressure to grow
   - when the "buy" exception spreads beyond licensing
5. **Rewatch the whole talk** (whole, then parts, then whole again): note what you see now that you missed before.
