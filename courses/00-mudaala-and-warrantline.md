# Your own systems: Mudaala and Warrantline

## Mudaala 1: What it is and how a request travels
> A digital shopfront for small Ugandan shops: be found, then be contacted.

### The idea
Mudaala is evolving from a discovery-and-contact catalogue into coordinated commerce. The target transaction lifecycle includes in-app order creation, seller acceptance or rejection, payment integration, coordinated fulfilment by independent delivery partners, delivery status, reconciliation, customer care, and returns or refunds. Merchants retain their stock; Mudaala coordinates the transaction and accountability. Treat each capability as implemented only when its production route, user interface, data model, provider integration and regression test can be inspected. A schema or design note alone is not proof of a working feature.

One page view travels through five layers. The **phone browser** asks mudaala.store. A **Cloudflare Worker** runs the app (a **Next.js** app adapted for Workers by **OpenNext**). The app queries **PostgreSQL** hosted on **Supabase**, through **Hyperdrive** (Cloudflare’s connection pooler) and **Prisma** (which turns TypeScript into database queries). Photos come from **Supabase Storage**.

Code lives in three places worth knowing: `src/app` (pages and API routes), `src/lib` (the rules of the business) and `prisma/schema.prisma` (what gets stored). A push to `main` makes GitHub Actions build, deploy, call `/api/health` and try to roll back if that fails.

### Examples
1. **Browsing.** Phone → Worker → database → a list of listings → phone.
2. **A shop uploads a photo.** The file goes to storage; the database keeps the reference to it.
3. **A bad deploy.** The health check fails and the workflow attempts to restore the previous version.

### Where people go wrong
Thinking the screen is the app. The screen only asks. The server decides who may do what, and the database remembers it.

### Problems
**Q1.** A buyer says “I paid on Mudaala.” Is that possible in the model the README describes?
**A1.** No. Payment happens outside the app.
**Q2.** Where would you look for the rule that stops one shop editing another’s listing: the screen or the server code?
**A2.** The server: the API route and `src/lib`.

### Key points
- Discovery and contact, not checkout
- Browser → Worker → Hyperdrive/Prisma → Postgres
- `src/lib` holds the rules; the schema holds the memory
- Pushes to main deploy with a health check

### Flashcards
- What does Mudaala not do? :: Checkout, payments, escrow, delivery dispatch, in-app chat.
- What runs the app? :: A Cloudflare Worker (Next.js through OpenNext).
- Where is data kept? :: PostgreSQL on Supabase.
- What is Prisma? :: The layer that turns code into database queries.

### Further study
- Lab: open `README.md` in isaJrKai/mudaala-cloudflare and draw the five layers from memory.
- Read: the Next.js and Cloudflare Workers documentation introductions.

## Mudaala 2: From listing to proven sale
> A click, an enquiry, a sale and a confirmation are four different facts.

### The idea
A person makes an account and a shop (`BusinessProfile`), then publishes a `Listing` (an offer or a request) with price in UGX, district and phone. Publishing checks ownership, content, contacts, location, expiry and limits. Buyers discover it; views, call taps, WhatsApp taps and shares are counted.

A serious buyer sends an `Enquiry`, which opens a conversation. The merchant later records a `Sale`. It can point back to the enquiry, and the buyer can be asked to confirm it (`SaleConfirmation`). Stock for sales lives in `BusinessProduct` and every change leaves a `StockMovement`.

The important design choice: **each step is separate evidence**. A WhatsApp tap is interest. A seller-recorded sale is the seller’s claim. A buyer confirmation is a second witness. None of them is proof of payment.

The same database also models wholesale (programmes, applications, accepted terms), affiliates, shop NFC/QR tags, notifications and moderation.

### Examples
1. **Tap only.** 40 WhatsApp taps and no sale records: demand signal, unknown revenue.
2. **Walk-in.** A sale recorded with no enquiry is marked as not coming from Mudaala or left unattributed.
3. **Catalogue versus stock.** A listing and a stock item are separate records. Selling out does not automatically prove the public listing says so. The repo’s own review calls this out.

### Where people go wrong
Adding taps, enquiries and sales together and calling it traction. That is **empirical evidence** mixed with hope.

### Problems
**Q1.** Rank by strength: WhatsApp tap, buyer-confirmed sale, seller-recorded sale.
**A1.** Buyer-confirmed, then seller-recorded, then tap.
**Q2.** Which record proves stock went down?
**A2.** A `StockMovement`.

### Key points
- Listing → discovery → enquiry → sale → confirmation
- Listing and stock product are different records
- Interest, claim and confirmation are not the same

### Flashcards
- What opens a conversation? :: An Enquiry.
- What is a SaleConfirmation? :: The buyer independently confirming a recorded sale.
- What records a stock change? :: StockMovement.
- Listing types? :: Offer or request.

### Further study
- Lab: read `docs/research/mudaala-commerce-system-review/02-end-to-end-workflows.md`, close it, and draw Workflow B.

## Mudaala 3: Recording a sale without breaking anything
> Idempotency, transactions and locks, in your own code.

### The idea
Open `recordMerchantSale` in `src/lib/merchant-operations.ts`. It runs inside one **database transaction**: everything succeeds or nothing does.

1. **Seen this request before?** It looks for the merchant’s `idempotencyKey`. It also compares a **fingerprint** of the sale details. Same key and same details: return the old sale. Same key, different details: refuse with error 409.
2. **Is the enquiry yours?** A merchant cannot attribute a sale to someone else’s enquiry.
3. **Lock the products** with `FOR UPDATE`, in sorted ID order. Two sales of the same item now wait in line. Sorting means two requests never each hold what the other wants (a **deadlock**).
4. **Check** the products exist, quantities suit the unit, and there is one currency.
5. **Write** the sale, its lines and the stock movements together.

A final safety net: if two identical requests race, the database’s unique rule rejects the second (Prisma code `P2002`) and the code fetches the first.

### Examples
1. **Weak network.** The shopkeeper taps twice. One sale, one stock reduction.
2. **Last bag of cement.** Two staff sell it at once. The lock makes the second read the updated stock.
3. **Crash halfway.** The transaction rolls back, so there is no sale without its stock movement.

### Where people go wrong
Believing a disabled button prevents doubles. Retries happen below the screen.

### Problems
**Q1.** Key K1 is reused with quantity 3 instead of 2. Result?
**A1.** 409: same key, different details.
**Q2.** Why lock in sorted order?
**A2.** So all requests take locks in the same order and cannot deadlock each other.
**Q3.** What would break without the transaction?
**A3.** A failure between steps could save a sale but not reduce stock.

### Key points
- One transaction: all or nothing
- Key plus fingerprint makes retries safe
- Row locks serialise competing sales

### Flashcards
- Two things checked for a replay? :: Idempotency key and request fingerprint.
- What does FOR UPDATE do? :: Locks the rows until the transaction ends.
- What is P2002 here? :: A unique-constraint violation, used to catch racing duplicates.
- Deadlock? :: Two processes each waiting on what the other holds.

### Further study
- Course link: the Idempotency chapter of the Thinking Tools volume.
- Lab: find `scripts/test-api.ts` and locate a test about repeats or stock.

## Mudaala 4: How discovery ranks products
> A score you can calculate by hand.
<!-- visual: ranking -->

### The idea
`src/lib/discovery-ranking.ts` adds five parts. **Relevance:** with a search, up to 40 for matching words plus 8 for category; without one, 32 for the chosen category. **Freshness:** 18 × e<sup>−hours/168</sup>. **Engagement:** 3.5 × ln(1+contacts) + 1.4 × ln(1+shares) + 0.45 × ln(1+views), capped at 18. **Locality:** 9 for the same area, 5 for the same district. **Exposure balance:** 9 − 2.2 × ln(1+times shown), plus 3 for a new shop, kept between 0 and 10.

Then results are grouped by seller and taken **one per shop per round**, so one large shop cannot fill the page. A rotation number changes which shop goes first.

Logarithms (ln) make the tenth contact worth much less than the first, which makes gaming harder. The file says the function is explainable: each result carries its reasons.

### Examples
1. **Fresh and near.** Right category, new today, same area, 3 contacts, 20 views, never shown: 32 + 18 + 6.2 + 9 + 9 = **74.2**.
2. **Popular and old.** Same category, 7 days old, same district, 30 contacts, 200 views, shown 500 times: 32 + 6.6 + 14.4 + 5 + 0 = **58.0**.
3. **Fairness.** The quieter new listing wins, on purpose.

### Where people go wrong
Calling it AI. It is a hand-written **heuristic**: clear, cheap and only as good as its weights.

### Problems
**Q1.** Freshness at 0 hours and at 168 hours?
**A1.** 18, and about 6.6.
**Q2.** A search matches 2 of 4 words, same category. Relevance?
**A2.** 0.5 × 40 + 8 = 28.
**Q3.** Which weight would you change to favour nearby shops, and what could go wrong?
**A3.** Locality. Far but better matches get buried. Test before and after.

### Key points
- Five additive parts
- Logs and caps limit gaming
- Round-robin by shop
- Weights are choices, so measure their effect

### Flashcards
- Five parts? :: Relevance, freshness, engagement, locality, exposure balance.
- Why logarithms? :: Each extra click counts less.
- Why group by seller? :: So one shop cannot dominate.
- Same-area bonus? :: 9.

### Further study
- Lab: change one weight on paper and recompute examples 1 and 2.
- Course links: Heuristics; Weights.

## Mudaala 5: State, security and what is not built
> Know the difference between designed, stored and working.

### The idea
`commerce-order-events.ts` defines a **state machine** for orders: PENDING_SELLER → ACCEPTED → PREPARING → READY → OUT_FOR_DELIVERY → DELIVERED → COMPLETED, with rejection, cancellation and returns. Only listed moves are allowed. Each event carries its own idempotency key.

The schema has `CommerceOrder` with a payment status, yet the README describes no checkout. In the copy I read (30 December 2026) I found no code creating a `CommerceOrder` directly. Treat it as **groundwork until a route and screen prove otherwise**.

Security you can point to: passwords hashed with **scrypt** and compared in constant time, **httpOnly** session cookies, ownership checks, rate limiting, admin multi-factor records and audit logs.

### Examples
1. **Illegal move.** COMPLETED → PREPARING throws an error.
2. **Legal move.** DELIVERED → RETURN_REQUESTED.
3. **Demo trap.** Showing a pitch deck “orders” screen because the table exists.

### Where people go wrong
“It is in the database, so we have it.”

### Problems
**Q1.** Can a REJECTED order be accepted later?
**A1.** No. Rejected has no next states.
**Q2.** Why not store plain passwords?
**A2.** A leak would expose them all; hashes are slow to reverse.

### Key points
- Allowed transitions are written down
- A table is not a feature
- Secrets and sessions are protected on the server

### Flashcards
- What is a state machine? :: Named states plus the allowed moves between them.
- Password hashing used? :: scrypt.
- What does httpOnly do? :: Page scripts cannot read the cookie.
- Designed vs working? :: Working is proven by a route, a screen and a test.

### Further study
- Lab: list three models in the schema and find the route that uses each.

## Warrantline 1: Reports are claims, checks decide truth
> A way to give work to AI workers without trusting what they say about it.

### The idea
An AI worker saying “all tests pass” is a **claim**. Warrantline runs the tests itself. Its README reports a trial where a worker said everything passed while 2 of 6 tests failed.

The loop: **decide** (record design choices) → **task new** (what, which files, which checks) → **task ready** (locks the task with a hash and the starting commit) → **packet** (a short brief for the worker) → worker works on its own branch and writes a report → **report check** → **verify** (runs the checks) → **accept** or **reject**. Warrantline never merges; you do.

Names: the repo still says **Baton** and **Torchpass** in places (`.baton/`, older specs). The command is `wrrntline`.

### Examples
1. **Honest failure.** Verify shows a red check; you reject with a follow-up task.
2. **Scope creep.** The worker edits a file outside `touches`; `diff_scope` fails.
3. **A warrant.** Like an engineer’s cube test: the supplier’s word is replaced by a result.

### Where people go wrong
Writing weak checks, then trusting the green. A check that a file exists says nothing about whether it works.

### Problems
**Q1.** Order these: verify, packet, ready, accept.
**A1.** ready, packet, verify, accept.
**Q2.** Why lock the task before work starts?
**A2.** So neither side can quietly move the goalposts.

### Key points
- Claim → check → verdict
- Tasks are locked before work
- The worker gets a short packet
- A human merges

### Flashcards
- Warrantline’s central rule? :: Reports are claims; checks decide truth.
- What is a packet? :: The compiled task brief for a worker.
- What does ready do? :: Locks the task and records the base commit.
- Does it merge code? :: No.

### Further study
- Lab: in a scratch folder, follow the README quickstart once from start to finish.
- Course links: Empirical evidence; Formal vs informal fallacy.

## Warrantline 2: Checks and why they can be trusted
> Seven kinds of evidence, run on a clean copy.

### The idea
Check types: **cmd** (run a command), **diff_scope** (only allowed files changed), **grep** (text must or must not appear), **file_exists**, **contract**, **no_secrets**, **report_matches** (the report agrees with reality).

Verification runs in a **separate git worktree** at the worker’s commit, so uncommitted files on your machine cannot make it pass. Commands are limited by a policy and can run in a locked-down **Docker** container. Test files and task files are **protected**: a worker should not be able to pass by editing the exam.

Checks have **strength**. One that exercises behaviour is stronger than one that finds a word.

### Examples
1. **grep trap.** “The function name appears” passes even if the body is empty.
2. **Behaviour check.** A test that feeds two inputs and compares outputs.
3. **Missing report.** A `report_matches` check fails rather than being skipped.

### Where people go wrong
All-green with no behaviour check.

### Problems
**Q1.** Write three checks for “add a phone-number validator”.
**A1.** diff_scope for the two files; cmd running tests with valid and invalid numbers; no_secrets.
**Q2.** Why a clean worktree?
**A2.** To judge what was committed, not what happens to sit on a disk.

### Key points
- Seven check types
- Clean worktree, protected tests
- Behaviour beats presence

### Flashcards
- Which check stops scope creep? :: diff_scope.
- Which catches leaked keys? :: no_secrets.
- Strongest kind of check? :: One that tests behaviour.
- Where does verify run? :: In a separate git worktree.

### Further study
- Lab: read `project-memory/tasks/T-0013.md` and label each check strong or weak.

## Warrantline 3: The ledger, memory and your capstone
> An append-only history that shows tampering.

### The idea
Every event (packet issued, claim, check result, decision) is one line in `project-memory/ledger.jsonl`. Lines are **hash-chained**: each carries a fingerprint tied to the one before, so altering history breaks the chain. Optional **Ed25519 signatures** show which key wrote an event. `doctor` checks integrity.

`project-memory/` also holds `STATE.md` (where we are), `decisions/`, `tasks/` and `reports/`. When a file behind a verified claim changes, the claim becomes **stale**: true then, unproven now.

**Capstone.** Use Warrantline to make one small change to Mudaala on a branch: a task, two behaviour checks, a worker, a verdict. You learn both systems in one move.

### Examples
1. **Edited history.** Changing an old “reject” to “accept” breaks the hashes.
2. **Stale claim.** “Sales are idempotent” was verified; then the sale code changed.
3. **New worker.** A different model reads state and decisions instead of your long explanation.

### Where people go wrong
Treating a signature as proof the work is good. It shows who wrote it and that it was not altered.

### Problems
**Q1.** What does stale mean?
**A1.** The files behind the claim changed since it was checked.
**Q2.** Write the objective for your capstone in one sentence, with one thing it must not do.
**A2.** Your own answer. A good one is testable: “Reject a negative sale quantity with status 400, without changing the schema.”

### Key points
- Append-only, hash-chained ledger
- Signatures show origin, not quality
- Claims expire when code changes

### Flashcards
- Where is the ledger? :: project-memory/ledger.jsonl.
- What does a hash chain detect? :: Altered history.
- What checks integrity? :: wrrntline doctor.
- When is a claim stale? :: When its anchor files change.

### Further study
- Read: `docs/engineering-doctrine.md` in isaJrKai/warrantline.
