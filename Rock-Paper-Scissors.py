{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "06bb2659-8570-4229-9296-ce8322a13055",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Rock-Paper-Scissors (learning AI) — type 'quit' to exit.\n"
     ]
    }
   ],
   "source": [
    "import random\n",
    "from collections import Counter, deque\n",
    "\n",
    "options = [\"rock\", \"paper\", \"scissors\"]\n",
    "# what beats what\n",
    "counter = {\"rock\": \"paper\", \"paper\": \"scissors\", \"scissors\": \"rock\"}\n",
    "\n",
    "def decide_winner(player, computer):\n",
    "    if player == computer:\n",
    "        return \"tie\"\n",
    "    wins = {(\"rock\", \"scissors\"), (\"paper\", \"rock\"), (\"scissors\", \"paper\")}\n",
    "    return \"player\" if (player, computer) in wins else \"computer\"\n",
    "\n",
    "def normalize(inp):\n",
    "    return inp.strip().lower()\n",
    "\n",
    "def computer_choice_learning(history_counts, window_size=10, exploration_rate=0.2):\n",
    "    # exploration: pick random sometimes\n",
    "    if random.random() < exploration_rate or not history_counts:\n",
    "        return random.choice(options)\n",
    "    # choose player's most frequent recent move\n",
    "    most_common = history_counts.most_common(1)[0][0]\n",
    "    # pick the move that beats the user's most common\n",
    "    return counter[most_common]\n",
    "\n",
    "def main():\n",
    "    print(\"Rock-Paper-Scissors (learning AI) — type 'quit' to exit.\")\n",
    "    recent = deque(maxlen=50)         # track last N moves (adjustable)\n",
    "    hist = Counter()\n",
    "    while True:\n",
    "        player = normalize(input(\"Your move (rock/paper/scissors): \"))\n",
    "        if player in (\"quit\", \"q\", \"exit\"):\n",
    "            print(\"Goodbye.\")\n",
    "            break\n",
    "        if player not in options:\n",
    "            print(\"Invalid choice. Try again.\")\n",
    "            continue\n",
    "        # update history\n",
    "        recent.append(player)\n",
    "        hist = Counter(recent)\n",
    "        # computer uses frequency to choose; small exploration to avoid predictability\n",
    "        computer = computer_choice_learning(hist, window_size=50, exploration_rate=0.15)\n",
    "        print(f\"Computer chose: {computer}\")\n",
    "        result = decide_winner(player, computer)\n",
    "        if result == \"tie\":\n",
    "            print(\"It's a tie.\")\n",
    "        elif result == \"player\":\n",
    "            print(\"You win!\")\n",
    "        else:\n",
    "            print(\"Computer wins.\")\n",
    "        # optional: show stats\n",
    "        print(f\"Your recent counts: {dict(hist)}\\n\")\n",
    "\n",
    "if __name__ == \"__main__\":\n",
    "    main()\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "5e85f554-fe36-41bb-81be-b041203709cd",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python [conda env:base] *",
   "language": "python",
   "name": "conda-base-py"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.12.7"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
