# cap

A loop runs until the quota dies. cap stores a counter in `cap-state.txt` beside the current directory and exits 1 after N calls.

```
python cap.py --calls 2
python cap.py --calls 2
python cap.py --calls 2
```

```
cap: ok count=1
cap: ok count=2
cap: stop count=3 elapsed=0.3
```

Exit code is `1` when the count is greater than `--calls`, or when `--seconds` is set and the elapsed time since the first call is greater than that. `elapsed` is seconds on this clock. Delete `cap-state.txt` to reset.

```
python -m unittest test_cap.py
```

Standard library only.

What is not built yet is in [ROADMAP.md](ROADMAP.md): a separate counter file per command name.
