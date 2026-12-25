# Optimal multiagent pathfinding on trees with few agents

Shuming Chang · [changsm@buaa.edu.cn](mailto:changsm@buaa.edu.cn)

[Paper (PDF)](paper/main.pdf) · [LaTeX source](paper/main.tex)

The objective is the first time at which all labeled agents occupy their prescribed goals. An agent may wait or move one edge per step. A step may contain neither a vertex collision nor an exchange along an edge.

## Check a family of crossings

```sh
python3 check.py
```

For each of five trees the checker validates the stored trajectory and independently searches the two-agent configuration graph by breadth-first search. The optimal makespans range from 6 to 10. The input schedules are in [crossing_family.json](formal/strict_v41/crossing_family.json).

## Solve a labeled instance

The Lean sources use Lean 4.19.0 and its standard libraries. The build script compiles the modules imported by [RawCommand.lean](formal/strict_v41/RawCommand.lean). Use a POSIX shell for the following commands.

```sh
python3 build.py --list
python3 build.py
export LEAN_PATH="$PWD/build"
lean --run formal/strict_v41/RawCommand.lean formal/strict_v41/crossing13.json
```

The JSON fields are `root`, `parents`, `depths`, `starts` and `goals`. Indices start at zero. The root is its own parent. Equal positions in the last two arrays specify an agent's endpoints. To test one deadline, append a nonnegative integer to the last command. The proof uses parameter-dependent bounds that grow quickly with the number of agents.

## Build the paper

Run the Python examples with Python 3.10 or newer and assertions enabled. To typeset the paper with Tectonic, run the following from the repository root.

```sh
cd paper
tectonic main.tex
```

The vector figure is included. To regenerate it, run `python3 figure.py` in the paper directory with Matplotlib installed.
