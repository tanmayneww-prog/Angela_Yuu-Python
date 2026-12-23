# SECRET AUCTION


Bid = {}
continue_Bidding = True
while continue_Bidding:
    name = input("What is your name ?")
    price = int(input("What is your bid ? $"))
    Bid[name] = price 
    should_continue = input("Type Yes to add more bidders and no for none to add. ").lower()
    if should_continue == "no":
        continue_Bidding = False
        winner = max(Bid, key=Bid.get)
        print("Winner is", max(Bid, key=Bid.get) , " : " , Bid[winner])

    elif should_continue == "yes":
        print("\n" * 25)
