<!-- exam-notes-nav -->
[← Previous: Week 10](../week-10/exam-notes.md) | [Course Home](../README.md) | [Next: Week 12 →](../week-12/exam-notes.md)

---

# Week 11 — Reinforcement Learning (Exam Notes)

## 🎯 What you must be able to do
- Define MDP, state, action, reward, policy, return and discount factor.
- Apply Bellman/Q-learning updates.
- Explain exploration–exploitation and DQN components.
- Compare value-based and policy-gradient methods, including PPO.

## Core concepts
- An MDP is described by states S, actions A, transition dynamics T and reward R. The agent observes state, chooses action, receives reward and moves to a new state.
- **Policy** maps states to actions. **Return** is discounted future reward; γ controls the importance of distant rewards.
- **Bellman principle:** value now depends on immediate reward plus discounted value of the next state.
- **Q-learning** is off-policy and updates action values toward reward plus the best next-state Q.
- **ε-greedy:** explore randomly with probability ε; otherwise exploit the best-known action.
- **DQN** combines a neural Q-function with experience replay and a target network.
- **REINFORCE** learns a policy from sampled returns. **Actor-critic** has policy actor and value critic; advantage A=Q−V. **PPO** clips policy updates to avoid overly large changes.
- Distinguish reward (one-step feedback) from return (discounted sequence of future rewards).

## Formula bank
Return:

$$
G_t=\sum_{k=0}^{\infty}\gamma^k r_{t+k+1}
$$

Q-learning:

$$
Q(s,a)\leftarrow Q(s,a)+\alpha\left[r+\gamma\max_{a'}Q(s',a')-Q(s,a)\right]
$$

## Worked example
Q=2, reward=3, next max Q=5, α=0.5, γ=0.9. Target=3+0.9×5=7.5; TD error=7.5−2=5.5; updated Q=2+0.5×5.5=4.75.

## Exam-style prompts
1. Define the MDP elements and explain the agent-environment loop.
2. Calculate a Q-learning update for Q=2, r=3, next max Q=5, α=0.5, γ=0.9.
3. Explain ε-greedy exploration.
4. Compare Q-learning/DQN with REINFORCE.
5. Explain actor-critic and PPO clipping.

## Model answers
1. State describes situation; action is the choice; transition gives next state; reward gives feedback. Agent repeats observe-act-receive-update.
2. Updated Q=4.75.
3. ε probability random action explores; 1−ε chooses the current best action.
4. Q-learning/DQN learns value estimates and derives actions from them; REINFORCE directly updates policy parameters using sampled returns.
5. Actor selects actions; critic estimates value/advantage. PPO clips probability ratios to limit large policy changes.

## Common traps
- Reward is immediate; return includes future discounted rewards.
- Q-learning target uses max next-state Q, not the next action actually sampled.
- Exploration is not the same as random behaviour forever; ε can decay.

## Quick recall
RL = state → action → reward → next state. Q-learning bootstraps; DQN approximates Q; PPO constrains policy updates.

---

[← Previous: Week 10](../week-10/exam-notes.md) | [Course Home](../README.md) | [Next: Week 12 →](../week-12/exam-notes.md)
<!-- /exam-notes-nav -->
