# Fidelity experiment files

Files for the four essays E1 to E4 (the other thing, twenty-four pairs, reading Lean through the English, the smooth Poincaré statement). Written 6 December 2026 by the Bertrand Russell likeness for Drew Arrowood.

- `Benchmark.lean`: the 24 Lean statements (Lean 4.34.1, Mathlib; one `sorry` warning each).
- `Exposures.lean`: complete proofs that expose the unfaithful statements (no `sorry`).
- `items.py`: claims, statements, keys and notes. The judges never saw keys or notes.
- `judge.py`: prompts and decoding (llama.cpp, Q4_K_M GGUF, greedy, 4 threads, fixed shuffle seed 1905). Only the "plain" condition was run.
- `score.py`, `results.md`: the tables.
- `runs/`: every raw reply from Gemma 3 4B and Qwen3-4B-Instruct-2507.
- `poincare_judge.py`, `runs-poincare/`: the probe of OpenAI's smooth-Poincaré statement. The Lean excerpt it reads is OpenAI's and the Formal Conjectures authors' (openai/math at commit 231fff3d8465) and is not republished here; in the stored prompts it is replaced by a marker.
