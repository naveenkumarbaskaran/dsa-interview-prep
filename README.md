# 🧠 DSA Interview Prep — MAANG Edition

<div align="center">

<img src="assets/banner.svg" alt="DSA Interview Prep Banner" width="100%" />

![DSA](https://img.shields.io/badge/Data_Structures-0078D4?style=for-the-badge&logo=leetcode&logoColor=white)
![Algorithms](https://img.shields.io/badge/Algorithms-00897B?style=for-the-badge&logo=thealgorithms&logoColor=white)
![Python](https://img.shields.io/badge/Python_3-3776AB?style=for-the-badge&logo=python&logoColor=white)
![AI Tutor](https://img.shields.io/badge/AI_Tutor-FF6F00?style=for-the-badge&logo=openai&logoColor=white)
![Stars](https://img.shields.io/github/stars/naveenkumarbaskaran/dsa-interview-prep?style=for-the-badge&color=yellow)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

**150 curated problems · 12 pattern categories · AI-powered practice sessions**

*🤖 Built-in AI Tutor — works with Claude, GitHub Copilot, GPT-4, Gemini, Ollama, and more.*
*Open this repo in your editor and start a conversation to get quizzed, coached, or mock-interviewed.*

</div>

> **Philosophy**: Don't memorize solutions — learn **patterns**. Every hard problem is a combination of 2-3 patterns you already know.

---

## 🤖 AI-Powered Study Mode

This repo comes with an interactive AI tutor that works out of the box with **6 LLM providers**:

| Provider | How |
|----------|-----|
| **Claude** (Anthropic) | Open in Claude Code — reads `CLAUDE.md` automatically |
| **GitHub Copilot** | Open in VS Code with Copilot — reads `.github/copilot-instructions.md` |
| **OpenAI / GPT-4** | `python ai-tutor/tutor.py quiz --topic "trees" --provider openai` |
| **Google Gemini** | `python ai-tutor/tutor.py quiz --topic "trees" --provider gemini` |
| **Ollama (Local)** | `python ai-tutor/tutor.py quiz --topic "trees" --provider ollama` |
| **Azure OpenAI** | `python ai-tutor/tutor.py quiz --topic "trees" --provider azure` |

**What the AI tutor can do:**
- 🎯 **Quiz you** on any topic with real interview problems
- 🔍 **Review your code** for correctness, complexity, and edge cases
- 💡 **Explain concepts** with visual patterns and step-by-step walkthroughs
- 🎤 **Mock interview** you (Google, Meta, Amazon style) with scoring

```bash
# Quick start
pip install -r ai-tutor/requirements.txt
python ai-tutor/tutor.py quiz --topic "dynamic programming"
python ai-tutor/tutor.py interview --company meta
```

Or just ask **Claude/Copilot in chat**: *"Quiz me on sliding window problems"*

---

## 📋 Roadmap (12 Weeks)

| Week | Topic | Key Patterns | Problems |
|------|-------|-------------|----------|
| 1 | Arrays & Hashing | Two pointers, prefix sum, hash map | 15 |
| 2 | Sliding Window & Two Pointers | Fixed/variable window, shrink/expand | 12 |
| 3 | Stacks & Queues | Monotonic stack, BFS with queue | 10 |
| 4 | Linked Lists | Fast/slow pointer, reversal, merge | 10 |
| 5 | Binary Search | Search space reduction, boundary finding | 12 |
| 6 | Trees (BFS/DFS) | Preorder, inorder, level-order, path problems | 15 |
| 7 | Tries & Heaps | Prefix matching, top-K, merge-K | 10 |
| 8 | Backtracking | Subsets, permutations, constraint satisfaction | 12 |
| 9 | Graphs | BFS, DFS, topological sort, union-find | 15 |
| 10 | Dynamic Programming I | 1D DP, knapsack, LIS, house robber | 15 |
| 11 | Dynamic Programming II | 2D DP, interval DP, bitmask DP | 12 |
| 12 | Advanced & Mixed | Segment trees, bit manipulation, design | 10 |

**Total: ~150 curated problems**

---

## 📁 Repository Structure

```
├── 01-arrays-and-hashing/
│   ├── README.md          # Concepts, patterns, complexity
│   ├── patterns.md        # Pattern catalog with templates
│   └── problems/          # Solutions with explanations
├── 02-sliding-window/
├── 03-stacks-and-queues/
├── 04-linked-lists/
├── 05-binary-search/
├── 06-trees/
├── 07-tries-and-heaps/
├── 08-backtracking/
├── 09-graphs/
├── 10-dynamic-programming/
├── 11-bit-manipulation/
├── 12-intervals-and-greedy/
├── cheatsheets/
│   ├── complexity-cheatsheet.md
│   ├── python-tricks.md
│   └── pattern-recognition.md
└── mock-interviews/
    ├── google-style.md
    ├── meta-style.md
    └── amazon-style.md
```

---

## 🎯 How to Use

1. **Read the topic README** — understand core concepts and patterns
2. **Study the pattern templates** — these are your building blocks
3. **Solve problems in order** — Easy → Medium → Hard within each topic
4. **Time yourself** — Easy: 15 min, Medium: 25 min, Hard: 40 min
5. **Review after each topic** — revisit problems you struggled with

---

## ⏱️ Complexity Quick Reference

| Structure | Access | Search | Insert | Delete |
|-----------|--------|--------|--------|--------|
| Array | O(1) | O(n) | O(n) | O(n) |
| Hash Map | - | O(1)* | O(1)* | O(1)* |
| Linked List | O(n) | O(n) | O(1) | O(1) |
| Stack/Queue | O(n) | O(n) | O(1) | O(1) |
| BST (balanced) | O(log n) | O(log n) | O(log n) | O(log n) |
| Heap | - | O(n) | O(log n) | O(log n) |
| Trie | - | O(m) | O(m) | O(m) |

---

## 🏷️ Difficulty Legend

- 🟢 Easy — Warm-up, single pattern
- 🟡 Medium — Core interview level, 1-2 patterns
- 🔴 Hard — Stretch goal, 2-3 patterns combined

---

## 📚 Recommended Resources

- [NeetCode 150](https://neetcode.io/practice)
- [Blind 75](https://www.techinterviewhandbook.org/grind75)
- [LeetCode Patterns](https://seanprashad.com/leetcode-patterns/)
- *Cracking the Coding Interview* — Gayle McDowell
- *Algorithm Design Manual* — Steven Skiena

---

## 🤝 Contributing

PRs welcome! Add solutions with:
- Time/space complexity analysis
- Pattern identification
- Edge cases discussed
- Alternative approaches where applicable

## License

MIT — Use freely for your interview prep journey.
