print("Welcome to the auction")
auctionmembers={}
while True:
    bidder=input("Whats ur name?")
    amount=int(input("Whats ur bid amount?"))
    decision=input("are there any other bidders?").lower()
    if decision=="yes":
        auctionmembers[bidder]=amount
        print("\n"*100)
    else:
        auctionmembers[bidder]=amount
        break
highest=0
winner=""
for key in auctionmembers:
   if  auctionmembers[key]>highest:
       highest=auctionmembers[key]
       winner=key
print(f"The winner is {winner} with a bid of {highest}!")

