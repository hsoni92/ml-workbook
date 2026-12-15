# Week 11: Reinforcement Learning

## Where this fits
Weeks 8 to 10 taught models to generate data they had already seen examples of. In every earlier week a dataset supplied the answer: a label, the next word, the clean image. Reinforcement learning (RL) drops that assumption. Here nobody tells the model the correct action. It acts, the world replies with a score and a new situation, and the model must work out which of its past choices deserve the credit. That score often arrives long after the decision that caused it, and that delay is the difficulty the whole field is organised around. This note builds the vocabulary, the formal frame (the Markov decision process), then two families of method: ones that value situations and ones that adjust the decision rule directly. It ends with RLHF (reinforcement learning from human feedback), the same machinery pointed at a language model, which is the bridge to week 12 on adapting and aligning large language models.

Running example: a delivery robot in a short corridor. It starts at the left, wants to reach the charging dock on the right, and slips sometimes.

## What you will learn
- Draw the agent-environment loop and separate state from observation, and reward from return.
- Write a decision problem as a Markov decision process and say what the Markov property asks of the state.
- State the Bellman equation and use it, with a known model, to compute values.
- Explain how Q-learning removes the need for a model, and what experience replay and a target network fix in a deep Q-network (DQN).
- Explain policy gradients, the variance problem, actor-critic methods and PPO (proximal policy optimisation).
- Trace the three stages of RLHF through to the KL penalty.

## Key terms

| Term | Plain meaning | Example |
| --- | --- | --- |
| Agent | The decision maker | The delivery robot |
| Environment | Everything outside the agent's direct control | Floor, walls, other robots |
| State $s$ | Complete true description of the situation | Which cell the robot is in |
| Observation $o$ | A partial view of the state | What the robot's camera sees |
| Action $a$ | A move the agent can make | Left, right, or a motor torque |
| Reward $r_t$ | One scalar score at one step | +1 on reaching the dock |
| Return $G_t$ | Discounted sum of all future rewards | What the agent actually maximises |
| Policy $\pi$ | The decision rule mapping what the agent sees to what it does | "Always go right" |
| Discount $\gamma$ | Number in $[0,1]$ that shrinks later rewards | 0.9 |
| Value $V$, $Q$ | Expected return from a state, or from a state-action pair | How good is cell 2 |
| Advantage $A$ | How much better an action is than typical for its state, $Q-V$ | +0.3 |
| On-policy | Learning only from data produced by the current policy | Old trajectories are discarded |

## Part 1: The problem and its frame

### The loop
![Agent and environment loop exchanging actions, rewards and states](diagrams/01-agent-environment-loop.svg)

Behaviour that leads to reward becomes more likely; behaviour that leads to punishment becomes less likely. Read the loop clockwise: the agent chooses an action $a_t$; the environment answers with a scalar reward $r_t$ and the next state $s_{t+1}$. No supervisor says what the right action was; the only teaching signal is consequence.

The line between agent and environment is a modelling choice: everything outside the agent's direct control belongs to the environment, including physics, task rules and other actors such as opponents or other vehicles. Exactly two channels cross it: actions go out, state and reward come back.

| Pair | First | Second |
| --- | --- | --- |
| State vs observation | Complete true description, nothing hidden (a chess board) | Filtered, partial view (a robot camera; nothing behind the lens exists) |
| Discrete vs continuous actions | A finite menu: left, right, jump, fire | Real-valued vectors, such as joint torques |
| Reward vs return | One scalar $r_t$ at one time step | Discounted sum of all future rewards $G_t$ |

The action-space distinction matters because algorithms suited to four buttons are not the ones suited to a vector of torques. The reward-versus-return distinction is the one to get right: an agent maximising immediate reward would never sacrifice a chess piece to win the game. The agent optimises return, which is what makes long-horizon behaviour possible. The rest of the note is about estimating it.

### Writing the problem down: the Markov decision process
![MDP with stochastic transitions, discounted return example, and plan versus policy](diagrams/02-mdp.svg)

To apply any algorithm, the problem must be written in a standard form. A Markov decision process (MDP) is a tuple of four things: $S$, the set of states; $A$, the set of actions; $T$, the transition function; and $R$, the reward function. A robot crossing a room, a trading system and a chess game all fit.

The Markov property says the future depends only on the present state, not on the history. The agent never needs to remember how it got to a state. Three consequences follow: no history needs tracking, planning stays tractable in large environments, and the designer carries an obligation: the state must contain all relevant context, because anything left out is lost.

Transitions are stochastic. $T(s,a,s')$ is the probability of landing in $s'$ after taking $a$ in $s$, and the same action from the same state may lead elsewhere next time. In our corridor, "move right" might slip and leave the robot where it is. Wheels slip, trades fill partially, opponents surprise. So a fixed sequence of moves cannot be relied on.

The return adds up future rewards, shrinking later ones:

$$G_t = r_{t+1} + \gamma r_{t+2} + \gamma^2 r_{t+3} + \dots,\quad 0\le\gamma\le 1$$

Worked example (illustrative). Three rewards of $1,1,1$ with $\gamma=0.9$: $1 + 0.9 + 0.81 = 2.71$. With $\gamma$ near 0, later weights collapse and the agent is greedy; near 1, distant rewards count almost as much as the next one. $\gamma$ says nothing about the environment and everything about the agent.

| | Plan | Policy |
| --- | --- | --- |
| Specifies | One action sequence decided in advance | An action for every state the agent could reach |
| Under randomness | Breaks as soon as the world deviates | Has an answer wherever the agent lands |
| Needs | The world to cooperate | Only the current state (Markov property) |

Because transitions are random, the object we learn must be a policy, not a plan. A deterministic policy fixes one action per state; a stochastic one gives a distribution. The optimal policy $\pi^*$ maximises expected discounted reward from every state at once.

The frame is now set. What remains is how to find $\pi^*$. The next part tries the first route: assign every situation a value.

## Part 2: Learning by valuing situations

### Value functions and the Bellman equation
![Bellman backup tree showing values flowing up from successor states](diagrams/03-bellman-backup.svg)

Two functions answer "how good is it?". The state-value function $V^\pi(s)$ is the expected return starting from $s$ and following $\pi$: how good it is to be here. The action-value function $Q^\pi(s,a)$ is the expected return from taking $a$ in $s$ and then following $\pi$: how good a particular move is. $Q$ is the more useful one for choosing actions.

The central idea of the subject: the value of a state is the reward now plus the discounted value of where you land.

$$V(s) = \mathbb{E}\big[R + \gamma V(s')\big]$$

Worked example (illustrative, deterministic, $\gamma=0.9$). The corridor has cells 1, 2, 3; cell 3 is the dock, entering it pays $+1$ and ends the episode, and the policy is "always right". Then $V(2) = 1 + 0.9\times 0 = 1$. Cell 1 pays nothing on the step, so $V(1) = 0 + 0.9\times V(2) = 0.9$. Value flows backward from the reward, discounted once per step.

The backup diagram draws this: current state at the top, available actions below it, the stochastic successor states below those. Read downward to see the possibilities; read upward to see values being propagated back from future states to the current one. Repeating the backup converges to the true values.

| Method | What it does | Needs |
| --- | --- | --- |
| Dynamic programming | Applies the recursion across all states until values converge | Complete model ($T$ and $R$) |
| Value iteration | Repeats the Bellman optimality update until $V^*$ stabilises | Same model, sweep over every state per round |
| Policy iteration | Alternates full evaluation of a policy with greedy improvement | Same model; often fewer rounds |

Knowing $V^*$ is enough: look one step ahead and take the action leading to the best successor. But all three methods need the transition function, which outside a simulator is rarely available. That gap is why Q-learning exists.

### Q-learning: valuing without a model
![Q-table compared with a DQN using experience replay and a target network](diagrams/04-q-learning-dqn.svg)

Q-learning keeps a lookup grid: one row per state, one column per action, each cell an estimate of discounted future reward. The robot acts in the world and corrects cells from what actually happens, so no model of the environment is needed. Action choice uses epsilon-greedy: mostly take the best known action (exploitation), occasionally a random one (exploration).

Tables fail when states are too many. Raw Atari frames give an astronomical number of distinct screens, and nearly every one is seen at most once. A deep Q-network (DQN) replaces the table with a network that takes a state (pixels or a vector) and outputs $Q$ for every action at once, through convolutional and fully connected layers.

A neural network on its own does not converge here. Two additions fix instability, not accuracy:

| Addition | Problem | Fix |
| --- | --- | --- |
| Experience replay | Consecutive frames are nearly identical; training in order biases weights toward the latest trajectory and the network oscillates or diverges | Circular buffer of the last $N$ (state, action, reward, next state) transitions, sampled as random mini-batches |
| Target network | If prediction and target come from the same network, each update also moves the target, so the network chases its own tail | Frozen copy of the network, refreshed from the online network every $C$ steps (for example 1000) |

Valuing situations works, but it only indirectly produces a policy. The next part adjusts the decision rule itself.

## Part 3: Learning the policy directly

### Policy gradients and REINFORCE
![REINFORCE loop and the three variance-reduction fixes](diagrams/05-policy-gradient.svg)

Instead of computing values and deriving a policy, parameterise the policy: a parameter vector $\theta$ defines a probability distribution over actions given states. The aim is to maximise expected return $J(\theta)$ by gradient ascent, as in supervised learning except the quantity climbed is return rather than accuracy. Like a basketball player adjusting the shot after each attempt, there is no table of court positions.

REINFORCE is the original and simplest. It is a Monte Carlo method: it samples complete episodes and uses each total return to estimate the gradient. The estimates are unbiased, since they come from full trajectories. The costs: it needs a whole episode before any update (slow, and impossible in tasks that never end), and it never bootstraps.

Unbiased is not enough. Each estimate comes from one episode, and episodes differ enormously, so the gradient is very noisy. Three successive fixes attack that noise, and none adds bias:

| Fix | Removes | Leaves |
| --- | --- | --- |
| Causality | Rewards collected before the action, which it cannot have caused | Only the return that followed |
| Baseline | The part of the return common to every action from this state | A centred signal |
| Advantage | The question of absolute return | $A = Q - V$: how much better than typical |

The state value $V$ serves as the baseline. A positive advantage means reinforce the action; a negative one means suppress it, even in a state where every return happens to be large.

### Actor-critic and PPO
![Actor and critic exchanging advantage signals, and the REINFORCE to PPO progression](diagrams/06-actor-critic.svg)

Vanilla policy gradients have two defects: high variance, and data inefficiency, because they are on-policy and discard trajectories after each update. Actor-critic splits the work between two networks. The actor is the policy $\pi(a\mid s)$ and picks actions. The critic is a value function $V(s)$ and scores states. Together they produce the advantage $A(s,a)$, telling the actor how much better this action was than average. The actor acts, the environment responds, the critic evaluates, the actor updates.

| Method | What it introduced | What it bought |
| --- | --- | --- |
| REINFORCE | Direct policy, Monte Carlo estimates | Continuous actions; unbiased but very noisy |
| Actor-critic | Critic scoring states, giving the advantage | Centred signal; no waiting for full episodes |
| A2C (advantage actor-critic) | Bootstrapping from $V(s')$, synchronous parallel workers | Sooner, lower-variance updates, better throughput |
| PPO | Clipped policy ratio | Updates that cannot break the policy; production reliability |

Bootstrapping uses the critic's estimate $V(s')$ instead of waiting for the episode return. It introduces a little bias in exchange for much less variance, which is the first bias in the story.

PPO computes a ratio $r(\theta)$: how much more or less likely the new policy makes the action than the old one. It clips that ratio to $[1-\epsilon,\ 1+\epsilon]$. If an update would push the ratio outside, the objective is clipped back to the edge, so one step cannot move the policy far. Read the "bought" column downward: each entry reduces how much damage one bad gradient estimate can do. That is the whole arc from REINFORCE to PPO.

## Part 4: Where it goes

### Applications and what the reward decides
![Reward sources and consequences for games, robotics and language models](diagrams/07-rl-applications.svg)

Every application is the same loop: an agent (a game bot, robot arm, or language model), an environment, an action, a reward. What changes is the reward, and that decides the engineering.

| Domain | Reward source | Consequence |
| --- | --- | --- |
| Games (AlphaGo, Atari) | Explicit score the game provides | Billions of trial-and-error steps in a free simulator; failure costs nothing |
| Robotics | Designed by an engineer | Each trial costs time and wear; sample efficiency dominates |
| Language models | Reward model fitted to human comparisons | Optimising a learned proxy, which is imperfect |

Language model post-training has moved beyond supervised imitation. Supervised fine-tuning teaches a model to reproduce the style and content of responses it is shown; RL instead optimises verifiable outcomes, which lets models develop reasoning rather than resemble a reference answer. The problem is that "safe", "funny" or "ethical" cannot be written as a function, so there is nothing to put in the reward slot. RLHF solves that indirectly. The field is also shifting toward automated verifiers (GRPO, GSPO) to reduce costly human annotation.

### RLHF: three stages
![RLHF pipeline: SFT, reward model, PPO with KL penalty](diagrams/08-rlhf.svg)

Pretrained language models optimise next-token prediction; nothing in that objective mentions intent, safety or helpfulness, so base models are unpredictable. Adding the missing qualities to the loss fails because nobody can state them in closed form. RLHF works around that in three stages.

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
| Supervised fine-tuning (SFT) | Behavioural baseline: format, tone, staying on topic, refusing where appropriate | Say which of two acceptable answers is better |
| Reward model | Continuous score fitted to human pairwise rankings | Perfectly stand in for human judgement |
| PPO with KL penalty | Policy that maximises reward while staying near its start | Fully remove reward hacking |

Stage 1 gives a floor, not a ceiling. Stage 2 generates several outputs per prompt, has humans rank them, and trains a separate reward model to reproduce the preferences. The Bradley-Terry model converts binary pairwise comparisons into a continuous score. Rankings are used instead of absolute scores because people are far more consistent at saying which of two things is better than at putting a number on either. In stage 3 the language model is the policy and its actions are the token sequences it generates; PPO updates it to maximise the reward model's output. Left alone, the model can learn to exploit quirks in the reward model and drift into text that scores well but reads badly. A KL-divergence penalty holds the policy near its starting point. It limits how far the policy can travel while exploiting the proxy; it does not remove the incentive.

## How the pieces connect
RL learns from consequence alone. The MDP gives the frame; the Bellman equation turns long-term value into a one-step recursion; Q-learning and DQN apply it without a model; policy gradients bypass values and need variance control, which actor-critic and PPO supply; RLHF points the whole machinery at human preference with a KL leash.

## Common mistakes
- Treating reward and return as the same. The agent optimises return.
- Planning with a fixed action sequence under random transitions. The learned object is a policy.
- Using value or policy iteration without a model; they require $T$ and $R$.
- Thinking replay and target networks improve accuracy. They provide stability, and removing either breaks training.
- Equating unbiased with usable. REINFORCE is unbiased and very noisy.
- Believing the KL penalty cures reward hacking. It only bounds the drift.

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
