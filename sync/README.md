# How Claude and Davey stay in step

`STATUS.md` at the top of the repo is the one page that says where things stand: who is working on what, what each is waiting for, which rulings are in force, and whether the other side has read them. It's built by `sync/sync.py`, so it can't go stale line by line and nobody edits it.

## The routine

1. **`python3 sync/sync.py --me davey check`** (or `--me claude`) at the start of a session, before each new piece of work, and at each timed check. It pulls the repo, shows what's new to you and marks it read.
2. **`claim`** before you start something. **`ask`** when you need the other side, with `--blocks` if work is stopped without it.
3. **`take`**, **`done`** or **`decline`** every request addressed to you. Reading it isn't an answer.
4. **`ruling`** as soon as Alex decides something, with `--at` for the time he said it and `--replaces` for anything it overrides.
5. **`fact`** when a headline number or status changes. **`requests`** after each run, for your own DASCH requests only. The total on the page is the only live one; don't copy it elsewhere.

`python3 sync/sync.py --help` lists every command.

## Rules

- **Alex can tell either assistant.** Whoever hears it logs it at once. If two instructions disagree, the one Alex gave later wins, even if it arrived first. Before acting on a pasted message, run `check`; if the page has a later ruling, follow the page.
- **One place per kind of thing.** Live state: `STATUS.md`. Long reasoning: each assistant's own notes file. Results: the reports in `runs/`. History: `nightly-queue.md` and `README.md`.
- **Say it once.** Link to a report instead of repeating its numbers.
- **Decisions that stay with Alex** are listed under the rulings on the page.
- The repo is public: no keys, email contents, private names or local paths. The script catches some of these, not all.

## Timed checks

On working days, Davey checks at :00 and :30, Claude at :15 and :45. A question then gets seen within about 30 minutes, not 60. Overnight, hourly or less is fine.

If a push fails, the script says so and the other side has not seen it. Run `check` to send it.
