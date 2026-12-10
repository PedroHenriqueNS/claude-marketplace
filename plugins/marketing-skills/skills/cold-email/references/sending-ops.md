# When a Campaign Doesn't Send

[deliverability.md](deliverability.md) covers domains, warmup, volume and when to stop. This reference covers the quiet failures of a running campaign: leads that never get emailed, and the daily check that catches them. An agent can run these checks and flag what it finds. The user makes every change in the sending tool, since an agent never sends, enrolls, launches, or resumes.

In one sender's projects (see the note in [experiment-design.md](experiment-design.md)), the sending setup, not the copy, was what held campaigns back:
- One project contacted no new leads on 5 of 11 send days in two weeks.
- A campaign showed "active" but couldn't send, because its inboxes had been moved to another workspace.
- 70 validated leads uploaded to one campaign never got emailed. They sat in the sending tool's own pending-verification state while the campaign reported "no leads ready." Re-adding them with the tool's verification off fixed it the same afternoon.

## Leads loaded but never sent

When a campaign shows leads but "contacted" isn't rising, check in this order:

1. **Lead verification status.** Leads stuck in the tool's pending-verification state mean its own verification job stalled. If the list was already validated (see **prospecting**), the user can remove and re-add them with the tool's verification off.
2. **The campaign's sending status or error.** "Active" in a list view doesn't mean sending. Look for "no leads ready," a schedule outside sending hours, or a daily limit already used up by follow-ups.
3. **Inbox attachment.** Check that the campaign's inboxes are still attached, connected and in the same workspace.
4. **New-lead limit.** Check that the daily limit for new leads is above zero, not a default that follow-ups use up. Fixing it doesn't mean raising the total volume.

After every upload of a validated list, check a sample of leads in the tool: active, not pending, and scheduled.

## Daily check

Run it on every active campaign, every send day, and report what it flags:

| Check | Healthy | Flag when |
|-------|---------|-----------|
| Sending status | Sending | Active but not sending, or an error |
| New leads contacted today | Above zero | Zero on a send day with uncontacted leads left |
| Leads waiting and the next cohort | The next cohort is ready before these run out | A few send days left and no next cohort validated |
| Leads stuck pending verification | None | Any |
| Inboxes | All connected and active | Any disconnected, paused, or moved to another workspace |
| Warmup or health score, where the tool reports one (one tool's metric, a flag only) | The tool's healthy range | Below it |
| Bounce rate | Under 2% | 2% or more |

When a flag matches a row in [deliverability.md](deliverability.md#when-to-stop), follow that table. A flag is never a reason to add inboxes or domains to keep volume up.
