# Launch checklist

Everything to do before the public gets it, besides building. Copy it to `stages/06-release/output/[slug]-launch-plan.md` early, take out what does not apply, and tick it there. Prices and rules change: confirm each on its own page.

Phone apps also need [store-rules.md](../kits/mobile/store-rules.md).

## 1. Start early, free

- [ ] Find real testers. More than needed, because people drop out. *Owner*
- [ ] Check the name: web, stores, trademark register. *Claude searches, owner decides*
- [ ] Decide what the public may see: name, postal address, phone number, support email. *Owner*
- [ ] A password manager, a different password for each service, and two-step sign-in on email and GitHub first. *Owner*
- [ ] Choose prices and permanent IDs. Some can never change. *Owner, from Claude's suggestion*

## 2. Accounts

- [ ] In order, because later ones need earlier ones: web address, support email, hosting and server, email sender, stores, payments. *Owner*
- [ ] Use a general business name for them if there may be more products. *Owner*
- [ ] List each cost, and what a second product would add. *Claude*
- [ ] Know the limits of every free plan, and what happens above them. *Claude*

## 3. Connect and protect

- [ ] A test copy apart from the live one, with made-up people and pretend payments. Every change goes there first. *Claude*
- [ ] Spending limits, or alerts where there is no limit. *Owner and Claude*
- [ ] Daily backups, and one practice restore. *Claude*
- [ ] Crash reports, server error logs, and a warning if the server stops. *Claude*

## 4. Security

- [ ] An independent review of the finished product, and of the fixes from earlier reviews. *`security-reviewer`*
- [ ] Try to break into our own test copy: read someone else's data, get something for free, repeat a payment, use an old sign-in. Read the host's rules first. *`security-reviewer`*
- [ ] Search the code and its history for secrets, and turn on GitHub's secret scanning. *Claude and owner*
- [ ] Check packages with known problems, and whether they reach the shipped product. *Claude*
- [ ] Load test the test copy once, with made-up people. Nothing may be lost or counted twice. *Claude*
- [ ] Decide about abuse of sign-in emails and free offers. *Owner*
- [ ] One page for a leak: how to shut things off, change the keys, and whom to tell and how fast. *Claude drafts*
- [ ] Decide whether a paid security test is worth it. More so with payments of our own, health data, stored files or business customers. *Owner*

## 5. Legal

Claude is not a lawyer. It drafts, and someone who knows the law of the owner's country checks.

- [ ] Privacy page, terms, support page, and a way to delete an account. They must match what the product really does. *Claude drafts*
- [ ] Languages the law asks for. *Someone who knows the law*
- [ ] Minimum age, and children. *Owner, then the same person*
- [ ] Data kept in other countries, and who receives it. *The same person*
- [ ] Refunds, renewals and what runs out. *The same person*
- [ ] Business registration and tax, before the first sale. *Owner*

## 6. Launch

- [ ] Full test of the finished version on the devices it is for. *`qa-engineer`*
- [ ] Know how to go back to the version before. *Claude*
- [ ] A few people first, then everyone. *Owner approves*
- [ ] In the first week, look daily at crashes, errors and support messages. *Owner and Claude*
