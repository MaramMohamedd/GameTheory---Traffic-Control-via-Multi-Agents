"""Demo of the Person 1 part: python main.py"""
from traffic_game.dominance import iesds
from traffic_game.environment import TrafficEnvironment
from traffic_game.payoffs import ACTIONS, AGENTS, build_payoffs


def show(title, payoffs):
    print(f"\n=== {title} ===  cells are (NS, EW); rows = NS, columns = EW")
    print(" " * 7 + "".join(f"{a:>16}" for a in ACTIONS))
    for i, a in enumerate(ACTIONS):
        cells = (f"({payoffs[0, i, j]:.1f}, {payoffs[1, i, j]:.1f})" for j in range(3))
        print(f"{a:<7}" + "".join(f"{c:>16}" for c in cells))
    _, remaining, log = iesds(payoffs, (ACTIONS, ACTIONS))
    for step, (player, weak, strong) in enumerate(log, 1):
        print(f"  {step}. {AGENTS[player]}: remove {weak} (dominated by {strong})")
    print("  Remaining:", dict(zip(AGENTS, remaining)))


if __name__ == "__main__":
    show("No signal, equal queues", build_payoffs((3, 3)))
    show("NS has green", build_payoffs((3, 3), green="NS"))

    env = TrafficEnvironment(signal_period=5, seed=42)
    state, rewards, info = env.step(("GO", "STOP"))
    print("\nOne step:", state, rewards, info)
