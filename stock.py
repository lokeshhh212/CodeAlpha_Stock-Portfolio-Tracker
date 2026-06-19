import csv
d={"tata":100,"tcs":50,"idea":10}
total=0
n=int(input("enter how many stock do own:"))
for i in range(n):
    s=input("enter stock name:")
    q=int(input("enter quantity of stock:"))
    if s in d:
        total=total+d[s]*q
    else:
        print("the stock not exist")
print("total invesment:",total)
with open("portfolio.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["Total Portfolio Value"])
    writer.writerow([total])
