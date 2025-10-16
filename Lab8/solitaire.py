import random
import cs_queue
import cs_stack


def init_deck(size):
    """
    initializes a deck of cards using queues
    returns a queue - a deck of cards 1 through n(size) in order
    """
    deck = cs_queue.Queue(0, None, None)
    for i in range(1, size + 1):
        cs_queue.enqueue(deck, i)
    return deck


def random_draw(cards):
    """
    :param cards: a deck of cards either in order or shuffled
    :return: a random card from the given deck of cards or a random number from the queue
    removes the card from that deck as well
    """
    for i in range(random.randint(0, cards.size - 1)):
        temp = cs_queue.dequeue(cards)
        cs_queue.enqueue(cards, temp)
    return cs_queue.dequeue(cards)


def play_game(cards):
    """
    :param cards: deck of cards - queue
    :return: a 'victory pile' - stack of cards in ascending order starting with 1 and till its possible
    """
    discard1 = cs_stack.make_empty_stack()  # makes an empty discard stack
    discard2 = cs_stack.make_empty_stack()  # makes an empty second discard stack
    victory = cs_stack.make_empty_stack()   # makes an empty victory stack
    # draws a random card from the queue of cards and assigns it to first card drawn
    random_card = random_draw(cards)
    first_card_drawn = random_card
    # set of boolean checks if the card picked is 1 and if so it puts it into victory
    # if first card picked is not 1 then it goes in discard1 and last card picked is the first card picked
    if first_card_drawn == 1:
        cs_stack.push(victory, first_card_drawn)
        last_card = None
    else:
        cs_stack.push(discard1, first_card_drawn)
        last_card = first_card_drawn
    # a loop that iterates through the whole deck
    for i in range(cards.size):
        # if victory is not empty and discard1 is not empty, it checks if the top card of discard1 is next in order for victory
        # if so it adds it into victory and pops the card out of discard1
        # if this leaves discard1 empty, it sets last card as None otherwise, its the card on top of discard1 now

        while victory.size > 0 and discard1.size > 0 and cs_stack.top(discard1) == (cs_stack.top(victory) + 1):
            if cs_stack.top(discard1) == (cs_stack.top(victory) + 1):
                cs_stack.push(victory, cs_stack.top(discard1))
                cs_stack.pop(discard1)
                if discard1.size > 0:
                    last_card = cs_stack.top(discard1)
                else:
                    last_card = None
        # if victory and discard1 is not empty, it checks if the top card of discard1 is next in order for victory
        # if so it adds it into victory and pops the card out of discard2
        while victory.size>0 and discard2.size>0 and cs_stack.top(discard2) == (cs_stack.top(victory) + 1):
            if cs_stack.top(discard2) == (cs_stack.top(victory) + 1):
                cs_stack.push(victory, cs_stack.top(discard2))
                cs_stack.pop(discard2)
        #draws a new random card once neither discard pile's tops can be added to victory anymore
        current_card = random_draw(cards)
        # if the card is 1 or if it's next in order after the top card in victory,add it to victory
        # if card drawn is less than the top card in discard1 or None add it to discard2, otherwise add it to discard1
        if current_card == 1:
            cs_stack.push(victory, current_card)
        elif victory.size > 0 and current_card == (cs_stack.top(victory) + 1):
            cs_stack.push(victory, current_card)
        elif last_card is None or current_card < last_card:
            cs_stack.push(discard1, current_card)
            last_card = current_card
        else:
            cs_stack.push(discard2, current_card)
    # keeps checking top of discard piles and add to victory until its not possible
    # pops out the card it adds to victory from the discard pile it found it in
    while True:
        if cs_stack.size(discard1) > 0:
            top_discard1 = cs_stack.top(discard1)
        else:
            top_discard1 = None
        if cs_stack.size(discard2) > 0:
            top_discard2 = cs_stack.top(discard2)
        else:
            top_discard2 = None
        if cs_stack.size(discard1) > 0 and top_discard1 == (cs_stack.top(victory) + 1):
            cs_stack.push(victory, cs_stack.top(discard1))
            cs_stack.pop(discard1)
        elif cs_stack.size(discard2) > 0 and top_discard2 == (cs_stack.top(victory) + 1):
            cs_stack.push(victory, cs_stack.top(discard2))
            cs_stack.pop(discard2)
        else:
            break

    return victory


def main():
    size = int(input("Enter number of cards in the deck"))
    num_of_games = int(input("Enter number of games"))
    total = 0
    min_size = size
    max_size = 0
    for i in range(num_of_games):
        deck = init_deck(size)
        victory = play_game(deck)
        total = total + victory.size #calculates and updates the total size
        if victory.size > max_size: # calculates max size from games
            max_size = victory.size
        if victory.size <= min_size: #calculates min size from games
            min_size = victory.size
    average = total / num_of_games #finds average of all the games played

    print("Average number of cards in victory:", average)
    print("Minimum number of cards in victory:", min_size)
    print("Maximum number of cards in victory", max_size)


main()