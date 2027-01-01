#Task 2:stock portfolio track

user={}
stock_names=input("enter stock names like APPL,NVDA,AMZN:").upper().split(",")
stock_names=[names.strip() for names in stock_names]
stock_qty=input("enter a quantity like 1,2,3").split(",")
stock_qty=[int(q.strip())for q in stock_qty]
for names,qty in zip(stock_names,stock_qty):
    user[names]=qty

prices={"AAPL":332.67,"TSLA":362.57,"NVDA":123.62,"MSFT":428.19,"AMZN":258.59}
total_investment=0
for stock_names,stock_qty in user.items():
    if stock_names in prices:
        total_investment=total_investment+(prices[stock_names]*stock_qty)

print("total investment value $",total_investment)
try:
    with open("total investment value.txt","a") as f:
        f.write(str(total_investment)+"/n")
except FileNotFoundError:
        print("File Not Found")




