# Week 11: Reinforcement Learning

## What you will learn
- The agent-environment loop, and the difference between state vs observation and reward vs return.
- How a problem becomes a Markov decision process, and what the Bellman equation says.
- How Q-learning drops the world model, and what replay and target networks fix in a DQN.
- How policy gradients, actor-critic and PPO attack variance.
- How RLHF aligns language models with a reward model and a KL penalty.

## Introduction to RL
![Agent and environment loop exchanging actions, rewards and states](diagrams/01-agent-environment-loop.svg)

**Simple idea:** An agent tries things, the world replies with a score and a new situation, and the agent learns to do more of what scored well. Nobody ever tells it the right move.

**Analogy:** Teaching a dog tricks with treats: no instructions, only consequences, often delayed.

- Loop: agent picks action $a_t$; environment returns reward $r_t$ and next state $s_{t+1}$. Only two channels cross the boundary: actions out, state and reward back.
- The agent/environment boundary is a modelling choice: everything outside the agent's direct control (physics, rules, other actors) is environment.

| Pair | First | Second |
| --- | --- | --- |
| State vs observation | Complete true description (chess board) | Partial view (robot camera) |
| Discrete vs continuous actions | Finite menu: left, right, jump | Real vectors, e.g. joint torques |
| Reward vs return | Scalar $r_t$ at one step | Discounted sum of future rewards $G_t$ |

- The policy $\pi$ maps what the agent sees to what it does.
- A chess agent will sacrifice a piece (negative reward now) for large return later.

**Gotcha:** Reward and return are different; the agent optimises return, not reward.

## Markov decision processes
![MDP with stochastic transitions, discounted return example, and plan versus policy](diagrams/02-mdp.svg)

**Simple idea:** Write any decision problem as four lists: situations, moves, how moves change situations (with luck involved), and scores. The present situation is all you need to remember.

**Analogy:** A board game where only the current board matters, not how the pieces got there, and dice make outcomes uncertain.

- MDP tuple: $S$ states, $A$ actions, $T$ transition function, $R$ reward function.
- Markov property: the future depends only on the present state. Consequence: no history tracking, tractable planning, and a design duty to put all relevant context into the state.
- Transitions are stochastic: $T(s,a,s')$ is the probability of reaching $s'$ after $a$ in $s$. Wheels slip, trades fill partially, opponents surprise.
- Return: $G_t = r_{t+1} + \gamma r_{t+2} + \gamma^2 r_{t+3} + \dots$ with $0\le\gamma\le1$.
- Toy example (computed, not from source): rewards $1,1,1$ with $\gamma=0.9$ give $1+0.9+0.81=2.71$.
- $\gamma$ near 0: greedy, myopic. $\gamma$ near 1: far-sighted.

| | Plan | Policy |
| --- | --- | --- |
| Specifies | One fixed action sequence | An action for every reachable state |
| Under randomness | Breaks when the world deviates | Has an answer wherever the agent lands |

- Optimal policy $\pi^*$ maximises expected discounted reward from every state simultaneously.

**Gotcha:** Because transitions are random, the learned object must be a policy, not a plan.

## Value functions and the Bellman equation
![Bellman backup tree showing values flowing up from successor states](diagrams/03-bellman-backup.svg)

**Simple idea:** Give every situation a "how good is it to be here" number, and every move a "how good is this move" number. A situation is worth its reward now plus the discounted worth of where you land.

**Analogy:** A chess position's value equals what you win this move plus what the next position is worth.

- $V^\pi(s)$: expected return from state $s$ following $\pi$. $Q^\pi(s,a)$: expected return from taking $a$ in $s$, then following $\pi$. $Q$ is more useful for control.
- Bellman equation: $V(s) = \mathbb{E}\big[R + \gamma V(s')\big]$.
- Backup diagram: state at top, actions below, stochastic successor states below those. Read upward: values propagate back from future states to the current one; repeated backups converge to the true value.

| Method | What it does | Needs |
| --- | --- | --- |
| Dynamic programming | Apply the recursion across all states until convergence | Full model ($T$ and $R$) |
| Value iteration | Repeat the Bellman optimality update until $V^*$ stabilises | Same model |
| Policy iteration | Alternate full evaluation and greedy improvement | Same model; often fewer rounds |

- Knowing $V^*$ suffices: look one step ahead and take the action leading to the best successor.

**Gotcha:** All three need the transition function, rarely available outside a simulator. That gap is why Q-learning exists.

## Q-learning and deep Q-networks
![Q-table compared with a DQN using experience replay and a target network](diagrams/04-q-learning-dqn.svg)

**Simple idea:** Keep a cheat sheet scoring every move in every situation, and fix entries as you play. When there are too many situations, let a neural network fill in the sheet.

**Analogy:** A restaurant rating book you update after each meal; for a city too large for a book, you train a critic who guesses ratings.

- Q-table: one row per state, one column per action, each cell an estimated discounted future reward. No environment model needed.
- Epsilon-greedy: mostly take the best known action, occasionally a random one (exploration vs exploitation).
- Tables fail on pixels (astronomical numbers of Atari screens, most seen once). DQN: network takes the state and outputs $Q$ for all actions at once.

| Addition | Problem | Fix |
| --- | --- | --- |
| Experience replay | Consecutive frames nearly identical; training in order biases weights and causes oscillation | Circular buffer of last $N$ transitions (state, action, reward, next state), sampled as random mini-batches |
| Target network | Prediction and target from the same network, so each update moves the target too | Frozen copy refreshed from the online network every $C$ steps (for example 1000) |

**Gotcha:** Replay and target networks are about stability, not accuracy. Removing either breaks training.

## Policy gradient methods
![REINFORCE loop and the three variance-reduction fixes](diagrams/05-policy-gradient.svg)

**Simple idea:** Skip scoring situations; tune the decision rule directly, nudging it toward behaviour that earned more return.

**Analogy:** A basketball player adjusting their shot after each attempt, instead of first building a table of how good every court position is.

- Parameterise the policy with $\theta$; maximise expected return $J(\theta)$ by gradient ascent.
- REINFORCE: Monte Carlo, samples complete episodes. Unbiased, but needs a full episode before any update, so it is slow and unusable in non-terminating tasks; no bootstrapping.
- Variance problem: one episode per estimate and episodes differ hugely, so the gradient is noisy.

| Fix | Removes | Leaves |
| --- | --- | --- |
| Causality | Rewards before the action (it cannot have caused them) | Return that followed |
| Baseline | Part of return common to all actions in the state | Centred signal |
| Advantage | Absolute return question | $A = Q - V$: how much better than typical |

- Positive advantage: reinforce; negative: suppress, even when all returns are large.
- None of these add bias; each removes pure noise.

**Gotcha:** Unbiased does not mean usable. REINFORCE is unbiased and very noisy.

## Actor-critic methods
![Actor and critic exchanging advantage signals, and the REINFORCE to PPO progression](diagrams/06-actor-critic.svg)

**Simple idea:** One network plays (the actor), another judges how good the situation was (the critic). The judge's feedback tells the player how much better a move was than average.

**Analogy:** An athlete and a coach: the athlete acts, the coach scores the position, and the athlete adjusts.

- Vanilla policy gradient problems: high variance, and data inefficiency (on-policy: trajectories discarded after each update).
- Actor is the policy $\pi(a\mid s)$; critic is $V(s)$; the advantage $A(s,a)$ comes out of the pair.

| Method | Introduced | Bought |
| --- | --- | --- |
| REINFORCE | Direct policy, Monte Carlo | Continuous actions; unbiased but noisy |
| Actor-critic | Critic scoring states, advantage | Centred signal, no waiting for full episodes |
| A2C | Bootstrapping via $V(s')$, synchronous parallel workers | Sooner, lower-variance updates, throughput |
| PPO | Clipped policy ratio | Safe updates, production reliability |

- PPO ratio $r(\theta)$ compares new and old policy probability of the action; it is clipped to $[1-\epsilon,\ 1+\epsilon]$, so one step cannot move the policy far.
- Bootstrapping introduces a little bias in exchange for much less variance.

**Gotcha:** The whole REINFORCE-to-PPO arc is about limiting how much damage one bad gradient estimate can do.

## RL applications
![Reward sources and consequences for games, robotics and language models](diagrams/07-rl-applications.svg)

**Simple idea:** The same loop everywhere; only where the reward comes from changes, and that decides how hard the job is.

**Analogy:** Practising in a free video game versus practising on a real, breakable robot.

| Domain | Reward source | Consequence |
| --- | --- | --- |
| Games (AlphaGo, Atari) | Explicit score from the game | Billions of free simulated steps; failure costs nothing |
| Robotics | Designed by an engineer | Each trial costs time and wear; sample efficiency dominates |
| Language models | Reward model fitted to human comparisons | Optimising an imperfect learned proxy |

- LLM post-training goes beyond supervised imitation: RL optimises verifiable outcomes rather than resemblance to a reference answer.
- Safe, funny or ethical cannot be written as a function, so RLHF learns the reward from human rankings.
- Field trend: automated verifiers (GRPO, GSPO) to reduce costly human annotation.

## RLHF
![RLHF pipeline: SFT, reward model, PPO with KL penalty](diagrams/08-rlhf.svg)

**Simple idea:** Teach a model to behave, then teach a judge what people prefer, then let the model practise against the judge on a leash so it cannot cheat.

**Analogy:** An apprentice copies a master (SFT), a critic learns taste from rankings (reward model), then the apprentice improves under supervision tied to their starting style (KL penalty).

```mermaid
flowchart LR
    A[Base LM] --> B[SFT on instruction and response pairs]
    B --> C[Reward model from human rankings, Bradley-Terry]
    C --> D[PPO with KL penalty]
    B --> D
    D --> E[Aligned policy]
```

| Stage | Produces | Cannot do |
| --- | --- | --- |
| SFT | Behavioural baseline: format, tone, refusals | Say which of two good answers is better |
| Reward model | Continuous score from pairwise rankings | Perfectly stand in for human judgement |
| PPO + KL penalty | Policy maximising reward, close to start | Fully remove reward hacking |

- Base models predict next tokens; nothing in that objective mentions intent, safety or helpfulness.
- Rankings, not absolute scores, because people compare more consistently than they score. Bradley-Terry turns binary comparisons into a continuous score.
- Stage 3: the LM is the policy, token sequences are actions. The KL term holds the policy near its starting point, limiting drift while it exploits reward-model quirks.

**Gotcha:** The KL penalty limits how far the policy can travel while exploiting the proxy; it does not remove the incentive.

## Quick recall
**Q:** What makes RL different from supervised learning? **A:** No one gives the correct action; only delayed scalar consequences.
**Q:** What does an agent optimise? **A:** The discounted return $G_t$, not the single-step reward.
**Q:** What does the Bellman equation say? **A:** $V(s)=\mathbb{E}[R+\gamma V(s')]$: value is reward now plus discounted value of the next state.
**Q:** Why can't value iteration run in the real world? **A:** It needs a full model of transitions and rewards.
**Q:** What do replay and target networks fix? **A:** Replay breaks correlated frames; the frozen target stops a moving objective.
**Q:** What does the advantage measure? **A:** $A=Q-V$: how much better an action is than typical for that state.
**Q:** How does PPO stay safe? **A:** It clips the policy ratio to $[1-\epsilon, 1+\epsilon]$.
**Q:** Why the KL penalty in RLHF? **A:** The reward model is a proxy; KL limits how far the policy drifts exploiting it.

## One-line summary
RL learns from consequence alone: value-based methods score situations via Bellman and Q-learning, policy methods tune the decision rule while fighting variance up to PPO, and RLHF points the same machinery at human preference with a KL leash.

## Memorizing Tips & Mnemonics

### Vertical Acrostics

**MDP Tuple $(S, A, T, R, \gamma)$ — `STAR-G`**
- **S**tates: complete description of the current situation
- **T**ransitions: stochastic dynamics $T(s, a, s')$
- **A**ctions: moves available to the agent
- **R**ewards: immediate scalar feedback $r_t$
- **G**amma ($\gamma$): discount factor ($0 \to$ myopic, $1 \to$ far-sighted)

**Bellman Equation $V(s) = \mathbb{E}[R + \gamma V(s')]$ — `VALUE`**
- **V**alue of a state equals the
- **A**verage (expected)
- **L**ocal reward $R$ plus the
- **U**pcoming state's value $V(s')$,
- **E**ventually discounted by $\gamma$

**Q-Learning vs Policy Gradient vs Actor-Critic — `QPA`**
- **Q**-Learning: scores $(s, a)$ pairs; DQN adds **replay** + **target network** for stability
- **P**olicy Gradient: tunes $\pi_\theta$ directly; REINFORCE is unbiased but high-variance
- **A**ctor-Critic: actor picks actions, critic scores $V(s)$ to compute advantage $A = Q - V$

**Exploration vs Exploitation — `GREED`**
- **G**o with the best-known action ($1 - \epsilon$) — *Exploitation*
- **R**andomly try a new action ($\epsilon$) — *Exploration*
- **E**psilon-greedy balances both
- **E**arly training needs higher $\epsilon$
- **D**ecay $\epsilon$ as the agent learns

**RLHF Pipeline — `SRP`**
- **S**FT: teaches format, tone, and refusals (behavioural baseline)
- **R**eward Model: turns pairwise human rankings into a continuous score (Bradley-Terry)
- **P**PO + KL: maximises reward while tethering the policy near its SFT start

### Catchy Acronyms & Visual Hooks

| Concept | Hook | Memory Rule |
| --- | --- | --- |
| **R**eward vs **R**eturn | **S**tep vs **S**um | **R**eward $r_t$ is one **s**tep; **R**eturn $G_t$ is the discounted **s**um |
| **P**lan vs **P**olicy | **L**ist vs **L**ookup | **P**lan = fixed action **l**ist (breaks under randomness); **P**olicy = state-to-action **l**ookup |
| DQN Stability | **R**eplay + **T**arget | **R**eplay breaks correlated frames; **T**arget stops a moving objective |
| Variance Fixes | **CBA** | **C**ausality (ignore past) $\to$ **B**aseline (centre) $\to$ **A**dvantage ($Q - V$) |
| PPO Safety | **C**lip **R**atio | **C**lip $r(\theta)$ to $[1-\epsilon, 1+\epsilon]$ so one bad gradient cannot wreck $\pi$ |
