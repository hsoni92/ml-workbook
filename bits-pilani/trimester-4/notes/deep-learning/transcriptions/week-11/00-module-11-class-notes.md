# Module 11: Reinforcement Learning

> BITS Pilani Deep Learning study notes. For enrolled learners' personal study only.

## Contents
Eight topics in four parts, following the module's five lessons. Each part assumes the one before it.
- **Part A.** The problem, and its formal frame · Lesson 1
  - **1.** Introduction to RL: the loop, the boundary, and reward against return
  - **2.** Markov decision processes: the tuple, the property, gamma and optimal policies
- **Part B.** Learning by valuing · Lesson 2
  - **3.** Value functions and the Bellman equation: how good is here, and how good is this move
  - **4.** Q-learning and deep Q-networks: dropping the model, then scaling to pixels
- **Part C.** Learning the policy directly · Lesson 3
  - **5.** Policy gradient methods: optimising the decision rule itself
  - **6.** Actor-critic methods: splitting the work, and the clip that made it practical
- **Part D.** Where it goes · Lessons 4 and 5
  - **7.** RL applications: the same loop, and the reward that decides what is hard
  - **8.** RLHF: three stages from a behavioural floor to an aligned policy

**Consolidation**
- Concept map
- Glossary
- Self-check questions

## Module overview
Three modules of generative modelling end here, and the question changes. A model has been handed a dataset
and asked to describe it, generate from it or label it. Reinforcement learning asks something else: how does an
agent learn to act well in a world that answers back?
There is no supervisor. Nothing ever says what the correct action was. The only teaching signal is consequence,
arriving one scalar at a time and often long after the decision that caused it, which is the single difficulty the whole
field is organised around. This module builds the apparatus for learning from it: a vocabulary and a formal
framework, then two families of algorithm attacking the problem from opposite ends, one by valuing situations and
one by adjusting the decision rule itself. It finishes somewhere that may be unexpected, in the alignment of large
language models, which turns out to be exactly this machinery pointed at human judgement.

### Learning objectives
By the end of this module, you will be able to:
1. Draw the agent and environment loop and label every part, separating state from observation and a single reward from the discounted return.
2. Write a sequential decision problem as a Markov decision process, and say what the Markov property demands of the state representation.
3. Derive the Bellman equation and use value iteration or policy iteration to find an optimal policy when a model of the world is available.
4. Explain how Q-learning drops that model, and what experience replay and a target network each fix in a deep Q-network.
5. Choose between value-based, policy gradient and actor-critic methods, and trace the three stages of RLHF through to a KL penalty.

### How the module is organised

| Topic | What it covers | Lesson | Serves |
| --- | --- | --- | --- |
| 1 | The loop, the boundary, state against observation, reward against return | 1 · The problem and its frame | LO 1 |
| 2 | The tuple S, A, T and R, the Markov property, gamma, and optimal policies | 1 · The problem and its frame | LO 2 |
| 3 | V and Q, the Bellman equation, backup diagrams, value and policy iteration | 2 · Learning by valuing | LO 3 |
| 4 | The Q-table, epsilon-greedy, experience replay and target networks | 2 · Learning by valuing | LO 4 |
| 5 | Parameterising the policy, REINFORCE, variance, baselines and the advantage | 3 · Learning the policy directly | LO 5 |
| 6 | Actor and critic, A2C and bootstrapping, and the PPO clipped objective | 3 · Learning the policy directly | LO 5 |
| 7 | Games, robotics and language model post-training, and what the reward decides | 4 · Where it goes | LO 5 |
| 8 | The three RLHF stages, the Bradley-Terry reward model, and the KL penalty | 4 · Where it goes | LO 5 |

## Introduction to Rl

### Part A: Lesson 1
*Topic 1 of 8 · Serves learning objective 1*

### Learning by trial and error
Behaviour that leads to reward becomes more likely; behaviour that leads to punishment becomes less likely. Read
the loop clockwise. The agent selects an action a t. The environment, which is everything else, answers with a
scalar reward r t saying how good that step was, and the next state s t plus one. No supervisor ever says what
the correct action was. The only teaching signal is consequence.

### Where the boundary falls
The line between agent and environment is a modelling decision rather than a physical fact, and the rule is simple:
everything outside the agent's direct control belongs to the environment. That includes the physics of the
world, the rules of the task, and any other actors present, such as an opponent or other vehicles on a road. Exactly
two channels cross the boundary: actions going out, state and reward coming back.
> *FOUR DISTINCTIONS THAT THE REST OF THE MODULE DEPENDS ON*
Pair                              The first one                                   The second one
Agent and environment             What the agent directly controls                Everything else, including physics, rules and
other actors
State and observation             The complete true description, nothing          A filtered, partial view, as through a camera
hidden
Discrete and continuous           A finite menu: left, right, jump, fire          Real-valued vectors, such as joint torques
actions
Reward and return                 One scalar at one time step, r t                The discounted sum of all future rewards, G t
Why the last pair matters most an agent maximising immediate reward would never sacrifice a piece to win a game. The return is what
makes long-horizon behaviour possible, and estimating it is what the next six topics are about
*Figure 1.1 The vocabulary of reinforcement learning, set out as four distinctions rather than four definitions.*

### State, observation, and the action space
The state s is the complete true description of the world, with nothing hidden; a chess board is the classic example.
An observation o is a partial description, as a robot has through a camera where nothing behind the lens exists.
The action space comes in two flavours: discrete, a finite menu such as left, right, jump and fire, and continuous,
real-valued vectors such as joint torques. The distinction matters because the algorithms that suit a menu of four
buttons are not the ones that suit a vector.

### Reward against return, and the policy
Confusing these two is one of the most common mistakes in the field. The reward r t is a scalar handed back at a
single time step. The return G t is the cumulative, discounted sum of all future rewards from this point, and that is
what the agent actually optimises. A strong chess agent will sacrifice a piece, taking a negative reward now, to
collect a large positive return later. The policy pi is the decision rule mapping what the agent sees to what it does.

## Markov Decision Processes

### 2       Markov Decision Processes
*Topic 2 of 8 · Serves Learning Objective 2*

### The tuple S, A, T and R
An MDP is defined as a mathematical tuple, and those four letters are the minimal vocabulary for any sequential
decision problem, whether a robot crossing a room, a trading system or a game of chess. S is the set of states, A
the set of actions, T the transition function that carries the randomness of the world, and R the reward function.
Writing a problem in this form is the entry ticket for every algorithm that follows.

### The Markov property, and what it demands
The future depends only on the present, not on the entire history. The agent never needs to remember how it arrived
at a state, because the current state already encodes everything relevant. Three consequences follow:
computation simplifies since no history is tracked, planning stays tractable in large environments, and there is a
design obligation. The state representation must be rich enough to capture all relevant context, because
anything left out of it is simply lost.
> *WHY A POLICY IS A STRONGER OBJECT THAN A PLAN*
Property                        A plan                                         A policy
What it specifies               One sequence of actions, decided in            An action for every state the agent could reach
advance
Under stochastic                Breaks as soon as the world deviates           Has an answer ready wherever the agent lands
transitions                     from it
What it needs to be             The world to cooperate                         Only the current state, by the Markov property
executed
Optimality                      Good from one starting point                   Pi star is unimprovable from every state at once
Gamma is one number with a very large effect it decides nothing about the environment and everything about the agent, turning the
same algorithm on the same problem from far-sighted into myopic
*Figure 1.2 The consequence of stochastic transitions, which is that the object being learned has to be a policy rather than a plan.*

### Transitions are stochastic
Classical planning assumes an action has one effect: push the door and it opens. MDPs drop that. T of s, a and s
prime is the probability of landing in s prime after taking a in s, and the same action from the same state may lead
elsewhere on a different occasion. This is not decoration. Wheels slip on a smooth floor, a trade fills only partially, an
opponent is unpredictable. Because outcomes are probabilistic, a fixed sequence of moves cannot be relied
upon.

### Gamma, and what makes a policy optimal
The return is the next reward plus gamma times the one after, plus gamma squared times the next, and so on.
Gamma lies between zero and one and alone decides the agent's horizon: near zero the weights collapse
immediately and the agent behaves greedily; near one distant rewards count almost as much as the next one. A
deterministic policy fixes one action per state, a stochastic one gives a distribution, and pi star maximises
expected discounted reward from every state simultaneously.

## Value Functions and Bellman

### Part B: Lesson 2
Value Functions and Bellman Equation
*Topic 3 of 8 · Serves learning objective 3*

### Two questions, two functions
Agents must evaluate not just immediate rewards but the long-term consequence of every decision. The state-
value function V of s is the expected cumulative return from state s following a policy pi, and it answers how good
it is to be here. The action-value function Q of s and a is the expected return from taking action a in state s and
then following pi, which gives a per-action quality score and is the more useful question for control.

### The Bellman equation
The centre of gravity of the whole subject, and it can be said in one sentence: the value of a state today equals
the immediate reward plus the discounted value of the next state. Formally V of s is the expected value of R
plus gamma times V of s prime. Value now decomposes into a reward collected on this step plus the discounted
value of wherever the agent lands, and that recursion is what makes the quantity computable at all.
> *THREE WAYS TO USE THE BELLMAN RECURSION*
Method                            What it does                                       What it needs
Dynamic programming               Applies the recursion iteratively across all       A complete model: transition and reward
states until values converge                       functions both known
Value iteration                   Repeatedly applies the Bellman                     The same model, and a sweep over every
optimality update until V star stabilises          state per round
Policy iteration                  Alternates full evaluation of a policy with        The same model; often converges in fewer
greedy improvement of it                           rounds
The requirement that matters all three need the transition function. Outside a simulator it is rarely available, which is precisely the gap
Q-learning in the next topic exists to close
*Figure 2.1 The dynamic programming family, grouped by what each method does and by the assumption they all share.*

### The backup diagram
Worth being able to draw from memory. Read it downwards: the current state s at the top, the available actions
hanging from it, and from each action the successor states the environment might produce, since transitions are
stochastic. Then read it upwards, which is where the name comes from. Each Bellman backup propagates value
estimates from those future states back to the current one, and repeated backups converge on the true value.

### Turning the recursion into an algorithm
Three related methods do this. Dynamic programming is the family: it applies the Bellman recursion iteratively
across all states, and it requires a complete model of the environment, meaning the transition and reward
functions must be known. Value iteration repeatedly applies the optimality update until V star stabilises. Policy
iteration alternates full policy evaluation with improvement. Knowing V star is sufficient: the agent looks one step
ahead and takes the action leading to the best successor.

## Q-Learning and Dqn

### 4       Q-Learning and Deep Q-Networks
*Topic 4 of 8 · Serves Learning Objective 4*

### The Q-table and epsilon-greedy
Q-learning starts from a concrete data structure: a lookup grid with one row per state and one column per action,
each cell an estimated discounted future reward. Learning proceeds by acting in the world and correcting entries,
with no model of the environment required. Action selection uses an epsilon-greedy policy: most of the time
take the best known action, and occasionally take a random one, which is the exploration and exploitation trade-off
in its simplest form.

### Why tables break
Consider raw Atari pixel frames. The number of distinct screens is astronomically large, so storing a Q-value for
every state is computationally intractable, and almost every state would be visited at most once anyway. The
solution replaces the table with a deep network taking a state as input and outputting Q-values for all actions at
once: an input layer for pixels or a state vector, convolutional and fully connected hidden layers, and one output per
action.
> *TWO ADDITIONS, AND THE INSTABILITY EACH ONE REPAIRS*
Addition                       The problem it fixes                              How
Experience replay              Consecutive frames are nearly identical,          A circular buffer of the last N transitions,
so sequential training biases the weights         sampled as random mini-batches
and the network oscillates
Target network                 Prediction and target from the same               A frozen second copy, refreshed from the
network means every update moves the              online network every C steps
objective too
Neither is about accuracy both are about stability. Using a neural network to approximate Q is the obvious move; making that network
converge is what these two additions are for, and removing either one breaks training
*Figure 2.2 The two engineering additions that turned Q-learning with a neural network into a method that actually trains.*

### Experience replay
This fixes a problem in the data rather than the network. Sequential experiences are heavily correlated, since the
frames of a single second of play are almost identical, so training in the order events occur causes the network to
oscillate or diverge as each update biases the weights towards the most recent trajectory. The fix is a replay
buffer holding the last N transitions as state, action, reward and next state tuples in a circular queue, sampled as
random mini-batches.

### Target networks
The second source of instability, and the nickname says it well: the network chases its own tail. When the
predicted and the target Q-value come from the same network, every gradient update also moves the target, so the
objective keeps shifting and the optimisation never settles. The remedy is almost embarrassingly simple. Keep a
second copy, the target network, and copy weights into it only every C steps, for example every one thousand
updates. Between copies it is frozen.

## Policy Gradient Methods

### Part C: Lesson 3
*Topic 5 of 8 · Serves learning objective 5*

### Changing the target of learning
Rather than computing value functions and deriving a policy indirectly, the policy is parameterised directly: a
parameter vector theta defines a probability distribution over actions given states, and that distribution is what gets
adjusted. The objective is to maximise the expected cumulative return, written J of theta, by gradient ascent,
exactly as in supervised learning except that the quantity being climbed is return rather than accuracy.

### REINFORCE, and what it costs
The original policy gradient algorithm and the easiest to reason about. It is a Monte Carlo method: it samples
complete episodes and uses the total return of each to estimate the gradient. Three properties follow. The estimates
are unbiased, since they come from full trajectories. It requires an entire episode before any update, so learning is
slow and impossible in tasks that never terminate. And there is no bootstrapping anywhere in it.
> *THREE SUCCESSIVE ATTACKS ON THE SAME NOISE*
Fix                                What it removes                               What it leaves
Causality                          Rewards collected before the action           Only the return that actually followed the
was taken, which it cannot have               decision
caused
A baseline                         The part of the return common to              A centred signal, so good and bad actions
every action from this state                  separate
The advantage                      The question of absolute return               How much better than typical, A equals Q
entirely                                      minus V
None of these introduces bias each removes something that was pure noise. The bias only arrives in the next topic, where
bootstrapping trades a little of it for a great deal less variance
*Figure 3.1 The variance reduction sequence, which is the whole story of policy gradient methods between REINFORCE and actor-critic.*

### The variance problem
Unbiasedness alone is not enough. Because each estimate comes from a single sampled episode, and episodes
differ enormously from one another, the return varies wildly from run to run, and that variation creates an
unstable gradient signal which slows learning or derails it. One source of noise can be removed immediately: the
raw return includes rewards collected before action t was taken, and those cannot possibly have been caused by it.

### Baselines and the advantage function
The sharper question is not how much return followed an action but how much better that action was than what
would typically be done in this state. Formally the advantage is the action value minus the state value, A equals
Q minus V. The state value acts as a baseline, and subtracting it centres the signal, so a positive advantage means
reinforce this action and a negative one means suppress it, even in states where every return happens to be large.

## Actor-Critic Methods

### 6       Actor-Critic Methods
*Topic 6 of 8 · Serves Learning Objective 5*

### Three weaknesses, and the way out
Vanilla policy gradients compound three problems. High variance, because Monte Carlo sampling estimates
returns from full episodes and injects enormous noise into every update. Data inefficiency, because these are on-
policy methods, so trajectories are discarded after each update and fresh experience must be collected. And the
third is not a defect but the remedy: replace the raw return with something better behaved.

### Actor and critic
The architecture divides the work. The actor is the policy, pi of a given s, and it selects actions to maximise
expected return. The critic is a value function V of s, and its job is to score how good a state is. Out of the two
comes the advantage A of s and a, which tells the actor how much better this particular action was than average for
that state. The actor acts, the environment responds, the critic evaluates, and the actor updates.
> *FOUR STAGES, AND WHAT EACH ONE CHANGED*
Method                         What it introduced                            What it bought
REINFORCE                      Direct policy parameterisation and Monte      Continuous action spaces, and unbiased but
Carlo gradient estimates                      very noisy updates
Actor-critic                   A second network that scores states,          A centred signal, and the end of waiting for full
giving the advantage                          episodes
A2C                            Bootstrapping from the critic, plus           Sooner updates, lower variance, better
synchronous parallel workers                  throughput
PPO                            A clipped policy ratio bounded by one         Updates that cannot break the policy, and
minus and one plus epsilon                    production reliability
Read the column on the right downwards every entry is a reduction in how much damage one bad gradient estimate can do. That is
the whole arc from REINFORCE to PPO
*Figure 3.2 The progression from REINFORCE to PPO, read as four successive answers to one complaint about noise.*
A2C
Advantage actor-critic is the first practical algorithm of the family, and two changes matter. The first is the advantage
itself, which centres the learning signal. The second is bootstrapping: the critic's estimate of the next state's value,
V of s prime, is used in place of waiting for a full episode return, so updates arrive sooner and carry less
variance. The name also carries an engineering sense, since the synchronous variant runs parallel workers.

### PPO, and what it constrains
The algorithm most teams reach for first, and its central device is easy to picture. Each update computes a policy
ratio r of theta, measuring how much more or less likely the new policy makes the action than the old one did. PPO
limits that ratio to stay within one minus epsilon and one plus epsilon. If an update would push it outside the
band, the objective is clipped back to the edge, so a single step can never move the policy far, which is what
makes learning safe enough for production.

## Rl Applications

### Part D: Lessons 4 and 5
*Topic 7 of 8 · Serves learning objective 5*

### The same four components, everywhere
Every system in this topic is an instance of the loop from Topic 1. The agent is the decision maker, here a game bot,
a robot arm or a large language model. The environment is whatever it interacts with and receives observations
from. The action is what it may do, and the reward is the signal that shapes it. What changes between domains is
almost entirely the last of these.

### Games against robotics
Comparing the two shows how much the reward signal shapes the engineering. In gaming, systems like AlphaGo
and the Atari agents learn by pure trial and error, maximising an explicit scalar score the game already provides, in a
fully simulated environment where billions of training steps cost little and a failure costs nothing. In robotics, agents
learn physical control policies in real or simulated space, where neither of those holds and every trial has a cost.
> *THREE DOMAINS, ONE LOOP, AND A REWARD THAT BEHAVES VERY DIFFERENTLY*
Domain                         Where the reward comes from              What that decides
Games                          An explicit score the game               Billions of trial-and-error steps in a free simulator, and
already provides                         failure costs nothing
Robotics                       A designed signal, shaped by an          Every trial costs time and wear, so sample efficiency
engineer                                 dominates the choice of method
Language models                A reward model fitted to human           Optimising a learned proxy, with everything that follows
comparisons                              from a proxy being imperfect
The engineering follows the reward where a score already exists and failure is free, the loop runs billions of times. Where it does not,
almost all the effort moves into manufacturing a signal worth optimising at all
*Figure 4.1 The three application domains compared by the one thing that actually differs between them.*

### Language model post-training
The newest application area, and the one that changed the field's public profile. Post-training has moved beyond
supervised imitation because reinforcement learning lets models develop genuine reasoning capability by
optimising for verifiable outcomes rather than for resemblance to a reference answer. The paradigm shift is worth
stating carefully: supervised fine-tuning teaches the model to reproduce the style and content of responses it is
shown, which is a different objective entirely.

### Why RLHF was necessary
Concepts like safe, funny or ethical cannot be encoded as simple functions, so there is nothing to put in the
reward slot of the loop. RLHF solves this indirectly: humans compare and rank model responses, a reward model is
trained on those preference pairs, and that learned model then serves as a proxy objective for policy optimisation.
The field is now shifting towards automated verifiers, such as GRPO and GSPO, to reduce dependence on costly
human annotation.

## RLHF

### 8       RLHF (Reinforcement Learning through Human Feedback)
*Topic 8 of 8 · Serves Learning Objective 5*

### Why it is necessary at all
Pre-trained language models are optimised for next-token prediction, and nothing in that objective mentions
intent, safety or helpfulness, which is why base models are unpredictable without further guidance. The natural
response is to add the missing qualities to the loss function, and that is where the second obstacle appears: ethics,
humour and safety cannot be written into a loss, because nobody can state in closed form what they are.

### Stage one, supervised fine-tuning
Starting from a pre-trained base model, the model is fine-tuned on curated, human-written instruction and response
pairs. From these it learns to imitate the format, tone and style of desirable dialogue: to answer the question asked,
to stay on topic, to refuse where refusal is appropriate. That establishes a strong behavioural baseline. But it is a
floor, not a ceiling: imitation defines acceptable behaviour and cannot distinguish which of two acceptable answers
is better.
> *THREE STAGES, AND WHAT EACH ONE CAN AND CANNOT DO*
Stage                         What it produces                              What it cannot do
Supervised fine-              A behavioural baseline: format, tone,         Say which of two acceptable answers is better,
tuning                        staying on topic, refusing where              since imitation has no preference
appropriate
Reward model                  A continuous score fitted to human            Be a perfect stand-in for human judgement, which
pairwise rankings via Bradley-Terry           is why stage three needs a guard
PPO with a KL penalty         A policy that maximises the reward            Remove reward hacking entirely; the penalty limits
signal without straying far from its          the drift rather than the incentive
starting point
The KL penalty is the admission an optimiser pointed at a proxy will find wherever the proxy and the real thing disagree. The penalty
does not fix that; it limits how far the policy may travel while exploiting it
*Figure 4.2 The RLHF pipeline, with what each stage contributes set against the limitation that makes the next one necessary.*

### Stage two, turning judgement into a number
Multiple outputs are generated for a single prompt, human raters compare and rank them by quality and safety, and
a separate reward model is trained to replicate those preferences. The mathematics comes from the Bradley-Terry
model, which converts binary pairwise comparisons into a continuous score. Ranking is used rather than absolute
scoring because people are far more consistent at saying which of two things is better than at putting a number on
either.

### Stage three, and the penalty that protects it
The language model now acts as the policy, its actions being the token sequences it generates, and proximal
policy optimisation updates it to maximise the reward model's signal. Left alone that objective is dangerous,
because the model can learn to exploit quirks in the reward model and drift into degenerate behaviour that
scores well and reads badly. A KL-divergence penalty holds the policy close to where it started, which is what
keeps the optimisation honest.

## Consolidation

### Concept map

*One-page concept map from the PDF — see the module deck for the full diagram.*
REINFORCEMENT LEARNING
No supervisor says what the correct action was, so every method learns from consequence alone

### Part A: The Problem, and Its Formal Frame · Lesson 1
> *TOPIC 1                                                              TOPIC 2*
Introduction to RL                                                   Markov decision processes
agent acts, environment answers with reward and next                 the tuple S, A, T and R, and T carries the randomness
state                                                                Markov: the present state is all that must be remembered
state is complete, an observation is filtered                        gamma alone turns the agent far-sighted or myopic
the agent optimises the discounted return G t, not r t

### Part B: Learning By Valuing · Lesson 2
> *TOPIC 3                                                              TOPIC 4*
Value functions and Bellman                                          Q-learning and DQN
V of s: how good is here. Q of s and a: how good is this             a Q-table corrected by acting, chosen epsilon-greedy
move                                                                 tables fail on pixels, so a network predicts every Q at once
value now equals reward plus discounted next value                   replay breaks correlation, a frozen target stops drift
value and policy iteration both need a full model

### Part C: Learning the Policy Directly · Lesson 3
> *TOPIC 5                                                              TOPIC 6*
Policy gradient methods                                              Actor-critic methods
theta parameterises the policy; climb J of theta                     actor chooses, critic scores, advantage falls out
REINFORCE is unbiased and very noisy                                 A2C bootstraps instead of waiting for the episode
causality, a baseline, then A equals Q minus V                       PPO clips the ratio to one minus and one plus epsilon

### Part D: Where It Goes · Lessons 4 and 5
> *TOPIC 7                                                              TOPIC 8*
RL applications                                                      RLHF
games: a free score and free failure                                 SFT is a floor; it cannot rank two good answers
robotics costs; LLMs optimise verifiable outcomes                    Bradley-Terry scores, PPO optimises, KL limits drift
> *THREE THREADS THAT RUN THROUGH THE MODULE*
Consequence is the only                         Variance is the standing                    A proxy will be exploited
teacher                                         enemy                                       Point an optimiser at a learned
Nothing here was shown a correct                Causality, baselines, the                   stand-in and it finds where the two
answer to imitate. Every method                 advantage, bootstrapping and                disagree. The KL penalty is an
turns delayed, noisy consequence                clipping all make one estimate              admission of that, not a cure.
into a signal precise enough to                 quieter without making it wrong.
update on.

### Glossary

| Term | Definition | Topic |
| --- | --- | --- |
| Agent · environment | The agent is what selects actions; the environment is everything outside its direct control, including physics, task rules and other actors. The boundary is a modelling decision | 1 |
| State · observation | The state s is the complete true description of the world; an observation o is a filtered, partial view of it, as a robot has through a camera | 1 |
| Reward · return | The reward r t is a scalar at one time step. The return G t is the cumulative discounted sum of all future rewards, and it is what the agent actually optimises | 1, 2 |
| Markov decision process | The tuple S, A, T and R: states, actions, a transition function carrying the randomness, and a reward function. The policy pi, the agent's rule mapping every state to an action, is what gets learned over it | 2 |
| Markov property | The future depends only on the present, not on the history. It makes planning tractable and obliges the state representation to carry everything relevant | 2 |
| Gamma, the discount factor | A number between zero and one deciding how much future rewards count. Near zero the agent is greedy and myopic; near one it plans deeply into the future | 2 |
| V of s · Q of s and a | The state-value function asks how good it is to be here; the action-value function scores each action from here, which is the more useful question for control | 3 |
| Bellman equation | Value now equals the immediate reward plus the discounted value of the next state. Value iteration and policy iteration both turn this recursion into an algorithm, and both need a full model | 3 |
| Experience replay | A circular buffer of past transitions, sampled as random mini-batches, breaking the correlation between consecutive frames. Actions are chosen epsilon-greedy: mostly the best known, occasionally random | 4 |
| Target network | A frozen copy of the Q-network used to compute targets, refreshed every C steps, so the objective stops moving every time the online network is updated | 4 |
| REINFORCE | The original policy gradient method. Monte Carlo, unbiased, and very noisy, because each gradient estimate comes from a single complete episode | 5 |
| Advantage, A equals Q minus | How much better an action was than what would typically be done in that state. V                                Subtracting the state value as a baseline centres the learning signal | 5, 6 |
| Actor · critic | The actor is the policy and selects actions; the critic is a value function and scores states. The advantage comes out of the pair | 6 |
| PPO · clipped objective | Proximal policy optimisation bounds the policy ratio within one minus and one plus epsilon, so no single update can move the policy far enough to break it | 6, 8 |
| Reward model · Bradley- | A model fitted to human pairwise rankings, converting comparisons into a Terry                            continuous score that can stand in for a judgement nobody could write down | 7, 8 |
| KL penalty | A term holding the policy close to its starting point during RLHF, limiting how far it can drift while exploiting quirks in the reward model | 8 |


### Self-check
Ungraded retrieval practice. Answer from memory first, then check; the topic reference tells you where to look.
**Q1.** What makes the reinforcement learning problem different from supervised learning?
> No supervisor ever says what the correct action was. The only teaching signal is consequence, arriving one scalar at
> a time and often long after the decision that caused it. Topic 1
**Q2.** Where does the boundary between agent and environment fall, and who decides?
> Everything outside the agent's direct control is environment, including physics, the rules of the task and any other
> actors. It is a modelling decision, not a physical fact, and exactly two channels cross it: actions out, state and reward
> back. Topic 1
**Q3.** Why can a plan not be relied on in a Markov decision process?
> Because transitions are stochastic: the same action from the same state may lead elsewhere. Wheels slip, trades fill
> partially, opponents surprise you. A policy is needed, because it has an answer ready for every state the agent could
> reach. Topic 2
**Q4.** What do value iteration and policy iteration both require that Q-learning does not?
> A complete model of the environment, meaning the transition and reward functions must be known. Outside a
> simulator that is rarely available, which is the gap Q-learning exists to close. Topic 3, 4
**Q5.** A deep Q-network trained on consecutive frames oscillates. Name the cause and the fix.
> Consecutive frames are almost identical, so sequential training biases the weights towards the most recent trajectory.
> Experience replay stores transitions in a buffer and samples random mini-batches, which breaks that correlation. Topic
**Q6.** REINFORCE is unbiased. Why is that not enough?
> Because each estimate comes from a single sampled episode, and episodes differ enormously, so the gradient signal
> is extremely noisy. Unbiased and unusable are perfectly compatible. Topic 5
**Q7.** What question does the advantage function ask that raw return does not?
> Not how much return followed this action, but how much better it was than what would typically be done in this
> state. Subtracting the state value centres the signal, so good and bad actions separate even where all returns are large.
> Topic 5
**Q8.** In an actor-critic method, what does each half do?
> The actor is the policy and selects actions. The critic is a value function and scores states. The advantage falls out of
> the pair, and it is what the actor updates on. Topic 6
**Q9.** Supervised fine-tuning is called a floor rather than a ceiling. Why?
> It teaches imitation: format, tone, staying on topic, refusing appropriately. What it cannot do is say which of two
> acceptable answers is better, because nothing in an imitation objective expresses a preference. Topic 8
**Q10.** Why does RLHF need a KL penalty?
> The reward model is a learned proxy, and an optimiser pointed at a proxy finds wherever it disagrees with the real thing.
> The penalty holds the policy near its starting point, limiting how far it can travel while exploiting that gap. Topic 8
