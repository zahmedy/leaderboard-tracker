from leaderboard import Leaderboard


def main():
    lb = Leaderboard()
    lb.add_score("Alice", 50)
    lb.add_score("Bob", 30)
    lb.add_score("Charlie", 40)
    lb.add_score("Alice", 20) # Alice = 70 now

    print("Top 2:", lb.top(2))

    lb.reset("Alice")
    print("After reset:", lb.top(3))


if __name__ == "__main__":
    main()