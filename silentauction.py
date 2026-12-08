bid_logo=''' ___________
                         \         /
                          )_______(
                          |"""""""|_.-._,.---------.,_.-._
                          |       | | |               | | ''-.
                          |       |_| |_             _| |_..-'
                          |_______| '-' `'---------'` '-'
                          )"""""""(
                         /_________\
                         `'-------'`
                       .-------------.
                   /_______________\''''
print(bid_logo)

def find_highest_bidder(bidding_record):
    highest_bid=0
    winner=""
    for bidder in bidding_record:
        bid_amount=bidding_record[bidder]
        if bid_amount>highest_bid:
            highest_bid=bid_amount
            winner=bidder
    print(f"The winner is {winner} with a bid of ${highest_bid}")

bids={}
continue_bidding=True
while continue_bidding:
    name=input("What is your name? ")
    bid=int(input("What is your bid? $"))
    bids[name]=bid
    should_continue=input("Are there any other bidders? Type 'yes' or 'no'.\n").lower()
    if should_continue=="no":
        find_highest_bidder(bids)
        continue_bidding=False