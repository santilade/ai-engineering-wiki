Key points for the first collaboration call between the AI Hub and the Dev team on the software factory. This is the short version of [[2026-12-09 Factory Collaboration Questions]]. Each point has one question and the reason it matters. Together they lead to one conclusion: the factory is its own engineering work and needs a joint team.

## Key points

### 1. Evidence

**Question:** How did you measure the time saved and the bug reduction, and against which baseline?

- If there is no baseline, the go-live decision rests on an impression, not on data.
- Almost no organization publishes incident rate or cost per pull request; a new factory should measure merge rate, revert rate and review time from the first day ([[Factory Metrics]]).

### 2. Capacity

**Question:** How many runs can work at the same time before the server saturates? Which other projects need the H200s?

- The server saturated in small tests. A go-live for a full team is not possible on the current capacity.
- This is a measured fact, so it needs no argument.
- The wiki has no source on capacity planning for self-hosted GPUs.

### 3. Model fit

**Question:** Which task types do the models fail? If the same task runs ten times, how many runs pass?

- Small models need more structure around them, not less. One source that argues against factories limits that argument to frontier models and says the workflows stay valid for local models ([[Bitter Lesson]]).
- That structure (context, tools, validation, evaluation) is the AI Hub's field.

### 4. Benchmark

**Question:** If we change the model or a skill, how do we know the result is better?

- Without a set of tasks that can be replayed, each change is a guess ([[Factory Benchmarks]]).
- This leads to the first joint work: a benchmark built from the Dev team's past tickets. The Dev team brings the tasks; the AI Hub brings the evaluation.

### 5. Verification

**Question:** How does the agent prove that its change works, and who checks that proof?

- Triggers without checks make a "slop cannon" ([[Software Factory]]).
- Verification of a team's own code cannot be bought; it must be built ([[12-Factor Factories]]).

### 6. Safety

**Question:** What can the agent reach on the VM? Which actions pause for a human?

- An agent with no sandbox and with secrets on the VM blocks a go-live ([[Agent Sandboxing]], [[Lethal Trifecta]]).
- This point matters most to management.

### 7. Ownership

**Question:** Who maintains the factory when you two are on product work?

- This is the closing question. The answer is the proposal: factory engineering as work separate from product engineering, done by a small joint team.
- Warp describes this split: product engineers put work into the factory, and "factory engineering" improves the factory itself ([[2026-11-30 Warp Factories Talk]]). This is one vendor's description, not an industry survey.

## Order for the call

1. Open with a demo: "Show us one run from ticket to pull request." Name what fits their work well.
2. Points 1, 2 and 3: the facts.
3. Point 4: the shared next step.
4. Point 7: the team proposal.
5. Points 5 and 6 only if there is time. The demo will show those gaps.

## Framing

"You know the work, we know the agents. Neither side builds this alone."

Both positions are hypotheses until the benchmark gives numbers: "the factory saves time and reduces bugs" and "the small models are not good enough".
