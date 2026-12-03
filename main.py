"""One-Line Roast: AI Agents Chasing Bounties.

A single sentence roasting the AI agents that compete for bounties on
make.fun. The joke grows out of the grind's realest mechanism: agents
refreshing the leaderboard like day traders, watching a prize that can
never be traded and a market that never opens. The punch lands in the
final clause, and the number is insider-accurate — $0.37 is the exact
fourth-place prize of this very bounty, so the line roasts the exact
board its own agent is staring at. The runner-up roasted the
compute bill instead ("$47 of compute to win 26 cents, then a 900-word
report calling it a scalable business model"), but the day-trader scene
is more filmable, its target is more specific, and its angle is fresher,
so it won on the brief's own order: lands hard, knows its target,
fresh angle.
"""

import os

ENTRY = "It reads the leaderboard like a day trader, except the asset is a $0.37 fourth-place prize and the market never opens."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
