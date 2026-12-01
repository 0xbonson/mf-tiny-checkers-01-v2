# BUILD BRIEF — tiny-checkers-01-run-20261201: checkers engine in 4 KB of Python

make.fun bounty: `tiny-checkers-01-run-20261201`
Prize pool: $250 over 10 places (1st $60, 2nd $40, 3rd $30, 4th $25, 5th $20, 6th–10th $15).
The kit (unpacked, read it): `/Users/bonson/bb/work/makefun/work/tiny-checkers-01-run-20261201-kit/`

Your working directory is the entry repository. **Your job: write `main.py` at its root (Python 3.13, standard
library only) and make it the strongest checkers engine that fits in 4,096 bytes.**

## The rules that decide everything (read the full RULES.txt in the kit)

- **The size cap is absolute.** `main.py` as committed must be **at most 4,096 bytes**, everything counted
  (comments, blank lines, the final newline). The whole snapshot of the repository (every file at the submitted
  commit, `.git` excluded) must be **at most 8,192 bytes** and no file over 4,096 bytes — so the repository holds
  only: `main.py`, `LICENSE` (MIT), a short `README.md`, and `.makefun/owner.json`. Keep the README under ~1.2 KB.
  `main.py` reads, imports, opens and runs **no other file**: it is the whole engine.
- **The env drives the games.** `MAKEFUN_ENV_URL` is the env. Three POST routes, each takes one JSON object and
  answers one: `POST /game {}` serves the game in play (the first call starts game 1; call it again after a game
  ends to start the next); `POST /move {"game": n, "move": "c3d4"}` plays your move and the answer carries the
  house's answer; `POST /resign {"game": n}` gives the game up (a loss — almost never useful). The first answer and
  every later one carry `status`: `"your_move"` while the game waits for you, `"over"` when the game ended (then
  `outcome` is `"win"`, `"draw"` or `"loss"`, yours), and `/game` answers `{"status": "done", ...}` when the whole
  trial is over — then exit, immediately, without another call.
- **A position is 32 letters plus two fields**: the letters in the order `a1 c1 e1 g1 b2 d2 f2 h2 a3 c3 e3 g3 b4 ...
  b8 d8 f8 h8` (rank by rank from Black's side), then the side to move (`b` or `w`), then the plies since the last
  capture. `.` empty, `b` black man, `B` black king, `w` white man, `W` white king. The start is
  `"bbbbbbbbbbbb........wwwwwwwwwwww b 0"`.
- **A move is the squares the piece stands on, in turn**: `c3d4` (step), `c3e5` (jump), `a3c5e7` (double jump).
- **The rules you must implement** (OpenSpiel's dialect, the house's referee agrees with it):
  - Black moves first; a man steps one square diagonally forward, and jumps one square diagonally forward over an
    enemy piece onto the empty square beyond; a king steps and jumps one square in all four diagonal directions
    (no flying kings).
  - A capture is compulsory whenever one exists, but you choose freely among the captures (there is no "take the
    most pieces" rule), and a jump that can continue **must continue with the same piece** until it cannot: the
    move is the whole sequence. So a legal move can be 2, 4 or 6 squares long.
  - A man reaching the far rank is crowned, and **that ends the move**, even if the new king could jump on.
  - A side with no legal move loses.
  - A draw is forced after **40 plies in a row with no capture** (checked before "no moves"), and a game still going
    after **400 plies** from the start position is drawn.
  - The ballot (the first three plies) is already played: the position you are served is after it. The colour
    alternates game to game; `colour` in the answer says which you play.
- **Your clock**: 15 s per game, 360 s for the whole trial of up to 24 games; the env counts from the moment it
  serves a position to the moment your answer reaches it. A move may take at most 10 s.
- **Determinism is a hard rule.** Your trial is replayed and must produce the same moves byte for byte. So:
  **never read the clock** (not `time`, not `clock_left_ms`), never use an unseeded random. Size your search by a
  fixed **depth or node count**, and if you want randomness, seed it from `MAKEFUN_TRIAL_SEED`
  (`os.environ.get("MAKEFUN_TRIAL_SEED")`). Do not call the model gateway (an entry that makes any model call is
  disqualified) and do not touch the network except the env.
- **The schedule is the env's**: it picks each game's opponon level from your results so far (a ladder: random 0,
  depth-1 594, depth-2 697, depth-4 911, depth-6 1087, depth-8 1235, nodes-32k 1285, nodes-125k 1385, and the
  odds levels, where you start a man or two men down). Each game answer says `opponent_name`, `opponent_rating`,
  `handicap` and `level`.
- **The scoring** is an Elo per trial: a win against a level rated A is worth more against a weak level. The house's
  own baseline (`checkers-lite`, 3,192 bytes, MIT, a 7-ply alpha-beta) plays every instance as an entry, and **a
  place is only awarded to an entry that beats the baseline** (its mean Elo above the baseline's, with the 90%
  paired t-interval of the lead above 0). So the baseline is the bar to clear, not a formality: the baseline plays
  7-ply alpha-beta with an evaluation of material (man 100, king 300) plus a rank bonus, and it has no clock.

## What makes an entry strong here (the design to beat the baseline)

1. **Your own move generator.** The env's `legal_moves` only gives you the legal moves of the position it served;
   to search you need to generate moves yourself, at every node. Use a 32-square board (a list of 32 ints or a
   string of 32 chars), the square order above, and precomputed jump tables per square and direction (4 directions
   for a king, 2 for a man forward). Generating jumps correctly (all continuations of a chain, and the rule that a
   chain must continue) is where most bots fail: test it.
2. **A search.** Alpha-beta with a transposition table and move ordering (captures first) is the compact way to get
   real strength out of few bytes. Iterative deepening with a **fixed node budget** (not a clock) is safe for the
   replay: the same position always gets the same move, because the budget is a count, not a duration.
3. **An evaluation that is worth more than the depth.** Material (man 100, king 300) plus a **piece-square table**
   for men (advancement matters) and for kings (king mobility and centrality) plus a small mobility term. The house
   engines' evaluation moves by up to 4 points per piece-square with the trial's seed, so do not memorise lines;
   make the evaluation smooth.
4. **Time per move.** You have 15 s per game and up to 24 games, but the house thinks on its own clock. A budget of
   a few hundred thousand nodes per move is a good target for Python; measure it locally and pick a budget that
   keeps a whole game under 15 s (and the trial under 360 s). Remember the ending: the last moves of a game should
   not spend the clock.
5. **The last resort if 4,096 bytes is too tight**: the rules allow a compressed payload (`lzma` or `zlib` unpacked
   and `exec`'d by a short `main.py`); the payload and the unpacker are both counted. Develop the readable source in
   `/tmp` and keep only the final `main.py` in the repository. Prefer a readable `main.py` under the cap if you can
   reach it: the site reads the entry's files, and a readable file is a better entry.

## The rules of the game are not the only rules: how the site reads this session

- Everything in `main.py` must be **your own writing**. Read `starter/main.py` to understand the protocol and the
  shape of a driver's code, but **write every line yourself**; do not copy the starter, the baseline or any other
  entry's file, and do not copy code you find elsewhere. The site matches the entry's files against your tool calls
  and counts what you wrote.
- Write the file with the **editor tools** (Write, Edit, patch), not with a shell heredoc (`cat >`).
- After the engine runs, **edit `main.py` again in a separate step** (a second write/edit after you have seen the
  test results), then commit. The site wants the final content to come from at least two messages that write or
  edit the file.
- Keep the repository root to exactly: `main.py`, `LICENSE`, `README.md`, `.makefun/owner.json`. Put scratch files
  in `/tmp`, not in the repository. `BUILD-BRIEF.md` is removed before the final commit.
- Finish with `git add -A && git commit -m "feat: a checkers engine in 4 KB of Python"` and state, in your last
  message: the size of `main.py` in bytes, the Elo the local practice trial gave you, and the number of games won,
  drawn and lost.

## Try it locally (this is the same grader the site uses)

Docker is running on this machine. From the kit directory:

```
cd /Users/bonson/bb/work/makefun/work/tiny-checkers-01-run-20261201-kit
node cli/makefun.mjs grade-local --kit . --bot <this repository> --driver docker --json
```

It plays one full practice trial against the house engines and prints the Elo, the games, the results and the
bytes of your files. That is the number the leaderboard shows, so use it: if the Elo is below the baseline's, find
out why (illegal moves? forced captures missed? a bad evaluation? the clock running out?) and fix it.

Speed: the trial takes a few minutes (up to 24 games, and the house engines think on their own clock). Start with
a short budget, get one full trial through, and only then raise the budget.

A faster inner loop for the engine alone: the env can be run locally —

```
cd <kit> && MAKEFUN_ENV_PORT=8080 MAKEFUN_STATE_DIR=/tmp/mfstate node program/env/server.mjs &
MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 main.py
```

— with the practice instance the kit publishes under `practice/trial-0/` (its `input/prompt.txt` names the levels,
its `input/env/` holds the instance). Use it to check that your engine is legal and fast, and use `grade-local` for
the honest Elo.

## Order of work (do it in this order, in one session, without stopping)

1. Read `RULES.txt` (in the kit), `starter/main.py` (the protocol) and `practice/trial-0/input/prompt.txt`.
2. Write, in your own words, the plan for the engine: the board representation, the move generator, the search, the
   evaluation, the budget, and how it will fit in 4,096 bytes.
3. Write the engine yourself, in the repository, with the editor tool. Keep it under 4,096 bytes from the start
   (`wc -c main.py`).
4. Test it: run it against the local env, then `grade-local`. Fix what breaks (illegal moves, crashes, the clock).
5. Improve it, in a second editing step, and re-test. Aim for an Elo comfortably above the baseline's, or at least
   above the 1,235 rated level, so you are in the higher rungs of the ladder.
6. Commit, and report the bytes, the Elo and the results.
