# Attribution by Business Type

"Which channel drives revenue?" needs a different source of truth, model, and method depending on how long the sale takes, how many people decide, and where the money goes. Choose the closest playbook, or combine them for product-led growth with a sales team.

## Contents
- B2B With Sales
- Ecommerce and DTC
- Product-Led Growth With Sales

---

## B2B With Sales

**What makes it hard:** deals take weeks or months and involve several people, such as a champion, a buyer, and users. Web analytics can't see many of the touches, such as a conference chat, a sales call, or a colleague's recommendation. There are few deals and each is large, so averages jump around.

**Why one touch isn't enough:** imagine 15 touches, over three months, by four people. "Last touch: direct" and "first touch: one LinkedIn ad" leave out most of what happened, including everything offline.

### Playbook

1. **Use the CRM as the source of truth** for closed deals and recurring revenue. Other tools help explain where deals came from. Pipeline and revenue reporting belong to **revops**; attribution supplies the source data.
2. **Show first-touch and position-based together.** First-touch shows which channels *started* accounts that became pipeline. Position-based credits the start and the close. Don't lead with last-touch alone, or marketing that creates demand may lose its budget.
3. **Ask people, and treat the answers as evidence.** Ask "How did you first hear about us?" on the **demo request or signup form**, then again on sales calls. This can catch podcasts, communities, and "a former colleague used you". Specific answers carry more weight than vague ones, but recall still isn't proof.
4. **Follow deals to revenue.** The form fill isn't the goal. Find out which channels start *qualified pipeline* and *closed revenue*. Break down each stage, such as MQL, SQL, and closed-won, by first-touch channel. Forms that never become sales aren't a win. Use cohorts old enough for their deals to close. **revops** owns the stage definitions.
5. **Choose tests that fit your volume.** With few deals, data-driven credit isn't reliable and geo tests are hard. For large programs, use randomized regions, accounts, or time blocks where you can. Turning a channel off for a quarter without a control group only suggests what happened, so check it against survey answers and the pipeline.
6. **Look at accounts as well as people.** Several people from one company may sign up, some with personal addresses. If you only look at individuals, credit may go to whoever filled in the form. See [Group contacts by account](first-party-tracking.md#group-contacts-by-account).

**Tools:** use the CRM as the source of truth, with a source and survey field. If you have permission, add a product analytics tool that uses internal user and account IDs (see [first-party-tracking.md](first-party-tracking.md)). Don't use tools that identify anonymous visitors.

**The B2B trap:** branded search and direct may look like your "best" channels because people who already know you use them. They may be capturing demand created elsewhere. Separate branded from non-branded search, and find out what's inside direct. A large share may mean earlier marketing works, but it can also mean existing customers, offline discovery, or lost tracking. Check before you move money.

---

## Ecommerce and DTC

**What makes it hard:** journeys are often short, frequent, and mostly online. Much of the budget goes to paid social, paid search, email, and SMS, and the sale is an order in your store. A common mistake is **over-attribution**, when several platforms claim the same order.

### Playbook

1. **Use the store or backend as the source of truth**, meaning real orders in your store and payment system, after refunds and cancellations. Check platform claims *against* that total. They never replace it, and you never add them together.
2. **Don't use platform ROAS to compare channels.** Platforms may include modeled and view-through conversions, and each has its own windows. Their ROAS can differ from incremental ROAS. It's useful for optimizing within one platform.
3. **Last-touch can work for quick, low-cost purchases.** For a cheap impulse buy, the last click may be a useful guide, though it still doesn't prove cause. For expensive products that need more thought, it can give retargeting and branded search too much credit.
4. **Consider MMM when the decision is worth it.** Its data needs, setup, and upkeep all cost money. It makes more sense with several large channels, offline spend (podcasts, TV, creators, or outdoor), enough history, and changes in spend. There's no universal monthly minimum. Until then, good UTMs, a survey, and targeted tests may tell you more.
5. **Test your biggest channels, especially ones that always get credit.** Consider holdouts or controlled geo tests for retargeting, branded search, and new-customer campaigns. **Incremental CPA** (extra spend ÷ *incremental* orders) should guide the budget. See [measurement-paradigms.md](measurement-paradigms.md).
6. **Ask after the purchase.** An optional "How did you first hear about us?" on the order confirmation page can reveal podcasts, organic social, and word of mouth. Those orders may otherwise show as direct or branded search. Treat the answers as evidence, not a share of sales.

**Tools:** use the store or backend as the source of truth and a post-purchase survey for context. Platform conversion data helps each platform optimize (see **conversion-tracking**). Native exports or a reporting connector can put platform numbers next to real orders. Add an MMM tool only when point 4 applies.

**The DTC trap:** if Meta claims 100 orders, Google claims 80, and your store has 120, you don't have 180 orders. You have 120. The claims add up to 60 more than that, but that doesn't show how many orders overlap. Some orders may have no claim, and some claims may be modeled, use different dates, or count refunded orders. Start from the 120, match the definitions, and use tests to decide where to spend. Don't just trust the platform that claims the most.

---

## Product-Led Growth With Sales

Many SaaS companies have both self-serve signups *and* a sales team for larger accounts. Use both playbooks:

- **Self-serve:** use the ecommerce approach, with the product or billing system as the source of truth, last non-direct, and a survey.
- **Sales-assisted:** use the B2B approach, with the CRM as the source of truth, position-based credit, pipeline stages, and a question at the demo.
- **Keep one internal user ID.** Connect the product account and CRM contact with your own ID after the person signs in or verifies their email. That lets you follow a customer who moves from self-serve to sales. Don't merge analytics profiles because two emails match. See [first-party-tracking.md](first-party-tracking.md#join-profiles-after-sign-in).
- **Report each path separately.** Blending a $50 signup with a $50,000 contract hides both stories. Count a customer who uses both paths once, and show the move from one to the other.
