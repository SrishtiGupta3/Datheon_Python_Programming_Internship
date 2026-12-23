import yfinance as yf
import csv

user=input("Enter your name: ")

print()
print("===================================================================================================================")
print(f"Hello {user}!")
print("Welcome To The Stock PortFolio Performance Tracker.")
print("===================================================================================================================")
print()

print("Enter your ticker info below: ")
print("Press 1 for adding info.\nPress 0 for stop adding the info.")

dict1={}
num=1
while num==1:
    valid=False
    key1=input("Enter ticker: ")
    key1=key1.upper()
    # checking the validity of ticker
    with open("info.txt","r",newline="") as file1:
        reader=csv.reader(file1)
        for row in reader:
            if key1==row[0]:
               valid=True
               break
    # If ticker is invalid, keep asking until a valid ticker is entered
    while valid == False:
        print("Invalid Ticker! Please enter a valid ticker.")
        key1 = input("Enter Valid Ticker: ")
        key1 = key1.upper()

        with open("info.txt", "r", newline="") as file1:
            reader = csv.reader(file1)

            for row in reader:
                if key1 == row[0]:
                    valid = True
                    break
    # Taking quantity
    while True:
        try:
            qty1 = int(input("Enter Quantity of ticker Bought: "))
            if qty1 > 0:
                break
            else:
                print("Quantity must be greater than 0.")
        except ValueError:
            print("Please enter a valid number.")

    # Taking purchase price
    while True:
        try:
            prc1 = float(input("Enter price of each stock: "))

            if prc1 > 0:
                break
            else:
                print("Price must be greater than 0.")

        except ValueError:
            print("Please enter a valid price.")
    dict1[key1]=(qty1,prc1)
    # Checking whether user wants to continue
    while True:
        try:
            num = int(input("Whether You Want to Add or Stop Adding (1/0): "))

            if num == 0 or num == 1:
                break
            else:
                print("Please enter only 1 or 0.")
        except ValueError:
            print("Please enter only 1 or 0.")
    if num==0:
        break

# If no stock was entered
if len(dict1) == 0:
    print("No stock information was entered.")
else:
    # getting current prices for my ticker
    lst1=[]
    for key in  dict1:
        ticker=yf.Ticker(key)
        curr_prc1=ticker.info["currentPrice"]
        lst1.append(curr_prc1)

    # printing portfolio summary:
    lst2=[]
    i=0
    invested_amt=0
    curr_price_total=0
    for key in dict1:
        dict2={}
        dict2["Ticker_Name"]=key
        dict2["Quantity"]=dict1[key][0]
        dict2["Purchase_Price"]=dict1[key][1]
        dict2["Current_Price"]=lst1[i]
        a=dict1[key][0]*dict1[key][1]
        invested_amt=invested_amt+a
        curr_price_total=curr_price_total+(lst1[i]*dict1[key][0])
        diff=(lst1[i]*dict1[key][0])-a
        if diff>0:
            b=(diff*100)/a
            dict2["Profit/Loss"]="Profit"
            dict2["Profit/Loss Percent"]=b
        elif diff==0:
            dict2["Profit/Loss"]="Break-Even"
            dict2["Profit/Loss Percent"]=0
        else:
            diff=-diff
            b=(diff*100)/a
            dict2["Profit/Loss"]="Loss"
            dict2["Profit/Loss Percent"]=b
        dict2["Invested_Amount"] = a
        dict2["Current_Value"] = lst1[i] * dict1[key][0]
        lst2.append(dict2)
        i=i+1

    # Creating CSV Summary File
    with open("portfolio_summary.csv","w",newline="") as file:
        writer=csv.DictWriter(file,fieldnames=lst2[0].keys())
        writer.writeheader()
        writer.writerows(lst2)

    # Creating Portfolio Report
    print()
    print("=" * 120)
    print(" " * 45 + "STOCK PORTFOLIO REPORT")
    print("=" * 120)
    print(f"Name: {user}")
    print()
    # Individual Holdings
    print("INDIVIDUAL HOLDINGS")
    print("-" * 120)
    
    print(f"{'Ticker':<12}"
      f"{'Quantity':<12}"
      f"{'Buy Price':<15}"
      f"{'Current Price':<18}"
      f"{'Invested':<15}"
      f"{'Current Value':<18}"
      f"{'P/L':<12}"
      f"{'P/L %':<10}")
    print("-" * 120)

    for j in lst2:
        print(f"{j['Ticker_Name']:<12}"
          f"{j['Quantity']:<12}"
          f"{j['Purchase_Price']:<15.2f}"
          f"{j['Current_Price']:<18.2f}"
          f"{j['Invested_Amount']:<15.2f}"
          f"{j['Current_Value']:<18.2f}"
          f"{j['Profit/Loss']:<12}"
          f"{j['Profit/Loss Percent']:<10.2f}")

    print("-" * 120)
    print()

    # Overall Portfolio
    print(" " * 45 + "OVERALL PORTFOLIO")
    print("-" * 120)
    print(f"{'Total Invested Amount':<30}: {invested_amt:.2f}")
    print(f"{'Current Market Value':<30}: {curr_price_total:.2f}")

    diff2 = curr_price_total - invested_amt

    if diff2 == 0:
       print(f"{'Overall Result':<30}: Break-Even")
       print(f"{'Profit/Loss Amount':<30}: 0.00")
       print(f"{'Profit/Loss Percentage':<30}: 0.00%")

    elif diff2 > 0:
       print(f"{'Overall Result':<30}: Profit")
       print(f"{'Profit Amount':<30}: {diff2:.2f}")
       b = (diff2 * 100) / invested_amt
       print(f"{'Profit Percentage':<30}: {b:.2f}%")

    else:
       diff2 = -diff2
       print(f"{'Overall Result':<30}: Loss")
       print(f"{'Loss Amount':<30}: {diff2:.2f}")
       b = (diff2 * 100) / invested_amt
       print(f"{'Loss Percentage':<30}: {b:.2f}%")

    print("-" * 120)
    print("=" * 120)    

    
