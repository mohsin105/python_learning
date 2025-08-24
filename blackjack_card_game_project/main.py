import random

class Card:
    def __init__(self, suit,rank):
        self.suit=suit
        self.rank=rank
    
    def __str__(self):
        # return self.rank["rank"] + " of " + self.suit
        return f'{self.rank["rank"]} of {self.suit}'

class Deck:
    def __init__(self):
        self.cards=[]
        suits=["spades","clubs", "hearts","diamonds"]
        ranks=[
            {"rank":"A","value":11},
            {"rank":"2","value":2},
            {"rank":"3","value":3},
            {"rank":"4","value":4},
            {"rank":"5","value":5},
            {"rank":"6","value":6},
            {"rank":"7","value":7},
            {"rank":"8","value":8},
            {"rank":"9","value":9},
            {"rank":"10","value":10},
            {"rank":"J","value":10},
            {"rank":"Q","value":10},
            {"rank":"K","value":10}
            ]

        for suit in suits:
            for rank in ranks:
                self.cards.append(Card(suit, rank))

    def shuffle(self):
        if len(self.cards)>1:
            random.shuffle(self.cards)

    # shuffle() 
    # print(cards)

    def deal(self,number):
        cards_dealt=[]
        for x in range(number):
            if len(self.cards)>0:
                card=self.cards.pop()
                cards_dealt.append(card)
            
        return cards_dealt

    # print(deal())
    # card_dealt=deal(1)
    # card=card_dealt[0]
    # rank=card[1]
    # print(card)
    # print(card[1].get("value"))
    # print(rank)

# Testing Deck Class


# deck1=Deck()
# deck2=Deck()
# deck2.shuffle()
# print(deck1.cards)
# print(deck2.cards)

# card1=Card("hearts",{"rank":"J","value":10})

# print(card1)
class Hand:
    def __init__(self,dealer=False):
        self.cards=[]
        self.value=0
        self.dealer=dealer
    
    def add_card(self,card_list):
        self.cards.extend(card_list)
    
    def calculate_value(self):
        self.value=0 #this resetting is important. 
        has_ace=False
        for card in self.cards:
            card_value=card.rank["value"]
            self.value+=card_value
            if card.rank["rank"]=='A':
                has_ace=True
        
        if has_ace and self.value>21:
            self.value-=10
    
    def get_value(self):
        self.calculate_value()
        return self.value
    
    def is_blackjack(self):
        # if self.get_value()==21: 
        #     return True
        # return False

        # shortcut: 
        return self.get_value()==21
    
    def display(self, show_hidden_cards=False):
        print(f'''{"Dealer's " if self.dealer else "Your "} Hand: ''')
        for index,card in enumerate(self.cards):
            if index==0 and self.dealer and not show_hidden_cards and not self.is_blackjack():
                print("hidden")
            print(card)
        
        if self.dealer is False:
            print("Value: ", self.get_value())
        

# deck=Deck()
# deck.shuffle
# hand=Hand()
# hand.add_card(deck.deal(2))
# print(hand.cards[1])

# print(hand.get_value())

# hand.display()


class Game:
    def play(self):
        game_number=0
        games_to_play=0

        while games_to_play<=0: #positive integer hoye gele break hobe auto
            try:
                games_to_play=int(input("How many games you wish to play: "))
                # break
            except Exception as e:
                print("Please Enter a number")

        while game_number<games_to_play:
            game_number+=1
            deck=Deck()
            deck.shuffle()
            player_hand=Hand()
            dealer_hand=Hand(True)

            for i in range(2): #each player gets assigned two cards in their hands. 
                player_hand.add_card(deck.deal(1)) 
                dealer_hand.add_card(deck.deal(1))
            
            
            
            print('*' *20)
            print(f'Game {game_number} of {games_to_play} ')
            print('*' *20)  
            player_hand.display()
            dealer_hand.display()
            if self.check_winner(player_hand, dealer_hand):
                continue

            choice=""
            while player_hand.get_value()<21 and choice not in ['s','stand']: #stand or s hole theme jabe
                choice=input("Please choose an option 'Hit' or 'Stand': ").lower()
                while choice not in ['h', 'hit', 's', 'stand']:
                    choice=input("Please enter 'Hit' or 'Stand' or (H/S) : ").lower()
                if choice in ['h','hit']:
                    player_hand.add_card(deck.deal(1))
                    player_hand.display()

            if self.check_winner(player_hand, dealer_hand):
                continue

            player_hand_value=player_hand.get_value()
            dealer_hand_value=dealer_hand.get_value()

            while dealer_hand_value<17:
                dealer_hand.add_card(deck.deal(1))
                dealer_hand_value=dealer_hand.get_value()

            dealer_hand.display(True)

            if self.check_winner(player_hand, dealer_hand):
                continue

            print("Final results: ")
            print("Your value ", player_hand_value)
            print("Dealer Value: ", dealer_hand_value)

            self.check_winner(player_hand, dealer_hand, True)   

        print("Thanks For Playing!!!!!!")
        # print(games_to_play)
    
    def check_winner(self,player_hand, dealer_hand, game_over=False):
        if not game_over:
            if player_hand.get_value()>21:
                print("You Loose, Dealer Win!")
                return True
            elif dealer_hand.get_value()>21 :
                print("Dealer Loose. You Win!!!!!!!!")
                return True
            elif player_hand.is_blackjack() and dealer_hand.is_blackjack():
                print("Both are black jack. It's a Tie!!!")
                return True
            elif  player_hand.is_blackjack():
                print("You have blackjack. You Win!!!!!!")
                return True
            elif dealer_hand.is_blackjack():
                print("Dealer have blackjack. Dealer Win!!!!!!")
                return True
            
        else:
            if player_hand.get_value() >dealer_hand.get_value():
                print("You Win!!")
            elif player_hand.get_value() == dealer_hand.get_value():
                print("It's a Tie!!!")
            else:
                print("Dealer Win!!!")
            return True
        return False

g=Game()
g.play()
