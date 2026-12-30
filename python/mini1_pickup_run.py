# Mini project 1: Pickup run manager (guided, Level 1 -> 2)
#
# Goal: rebuild the Python fundamentals you missed in the drills by using them
# for real: labels vs objects, copies, mutable defaults, dicts, generators, classes.
#
# How it works:
#   - Team.__init__ is a WORKED EXAMPLE (Level 1). Read it, then retype it yourself.
#   - Every other method is a stub (Level 2). The TODO says what it must do and
#     which drill mistake it guards against. Make the tests pass, one method at a time.
#   - Run the file after each method. Read every PASS/FAIL line.
#   - Timer rule: 25 min alone on a method, then ask for one hint.
import copy
import inspect


class Team:
    # ---- WORKED EXAMPLE (Level 1): read it, then retype it without looking ----
    def __init__(self, name, players=None):
        self.name = name
        # players=[] as a default would be ONE list shared by every Team (drill miss #5).
        # None + a new list inside means each Team gets its own.
        if players is None:
            players = []
        # list(players) copies the caller's list. Without it, self.players and the
        # caller's list are two labels on the SAME list (drill miss #1).
        self.players = list(players)

    # ---- Your turn (Level 2) ----
    def add(self, player_name):
        # TODO: add player_name to this team's players.
        self.players.append(player_name)

    def roster(self):
        # TODO: return the players, but as a COPY, so code outside can't change
        # the team by editing what you hand back.
        return self.players.copy()


class Run:
    def __init__(self):
        # TODO: give each Run its own empty points dict (name -> total points).
        # Trap: don't make it a class attribute (drill 2, block 11).
        self.points = {}

    def record(self, player_name, points):
        # TODO: add points to this player's total. A player with no points yet starts at 0.
        # Hint: dict.get(key, default).
        # Get the current player's points and add the points they just scored
        self.points[player_name] = self.points.get(player_name, 0) + points

    def leaderboard(self):
        # TODO: return a list of (name, total) tuples, highest total first.
        # Ties: alphabetical by name.
        # Hint: sorted(..., key=lambda item: (-item[1], item[0]))
        return None

    def matchups(self, teams):
        # TODO: a GENERATOR (use yield) that gives every pair of team names once:
        # for teams A, B, C -> ("A", "B"), ("A", "C"), ("B", "C").
        # Same pair rule as Two Sum: the inner loop starts at i + 1.
        pass


def copy_teams(teams):
    # TODO: return a copy of the list of teams where changing a copied team's
    # players does NOT change the original teams. Shallow or deep? (drill miss #4)
    return None


# ---------- Tests: read every line before saying it works ----------
results = []


def check(label, got, expected):
    status = "PASS" if got == expected else "FAIL"
    results.append(status)
    print(f"{status}  {label}: got {got}, expected {expected}")


# Team: worked example
a, b = Team("A"), Team("B")
a.players.append("ronan")
check("teams without players don't share a list", b.players, [])

names = ["kai", "jo"]
c = Team("C", names)
names.append("outsider")
check("team copies the list it was given", c.players, ["kai", "jo"])

# Team: your methods
t = Team("Shirts")
t.add("ronan")
t.add("marcus")
check("add puts players on the team", t.players, ["ronan", "marcus"])

r = t.roster()
if r is not None:
    r.append("intruder")
check("editing roster() output doesn't change the team", t.roster(), ["ronan", "marcus"])

# Run
run1, run2 = Run(), Run()
run1.record("ronan", 2)
run1.record("ronan", 3)
run1.record("marcus", 5)
run1.record("andre", 1)
check("record adds up points", getattr(run1, "points", {}).get("ronan"), 5)

run2.record("kai", 2)
check("two runs don't share points",
      run1.points.get("kai", "not in run1") if hasattr(run1, "points") else "no points dict",
      "not in run1")

check("leaderboard: highest first, ties by name", run1.leaderboard(),
      [("marcus", 5), ("ronan", 5), ("andre", 1)])

gen = run1.matchups([Team("A"), Team("B"), Team("C")])
check("matchups is a generator", inspect.isgenerator(gen), True)
if inspect.isgenerator(gen):
    check("matchups gives every pair once", list(gen), [("A", "B"), ("A", "C"), ("B", "C")])
    check("a generator is used up after one pass", list(gen), [])

originals = [Team("X", ["ronan"]), Team("Y", ["kai"])]
copies = copy_teams(originals)
if copies is not None:
    copies[0].add("stranger")
check("changing a copied team leaves the original alone",
      originals[0].players if copies is not None else "no copy returned", ["ronan"])
check("copy_teams returns new Team objects",
      copies is not None and copies[0] is not originals[0], True)

print(f"\n{results.count('PASS')} of {len(results)} pass")
