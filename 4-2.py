employeename = input("enter employee name ")
numShifts = int(input("enter number of shifts worked "))
numTransactions = int(input("enter number of transactions "))
TransactionValue = float(input("enter transaction dollar value "))
#calculators
productivityScore = (TransactionValue / numTransactions) / numShifts

if productivityScore <= 30:
    bonus = float(50.00)

if productivityScore >= 31 and productivityScore <=69:
    bonus = float(75.00)

if productivityScore >= 70 and productivityScore <=199:
    bonus = float(100.00)

if productivityScore >=200:
    bonus = float(200.00)
    
print("Employee Name: " + str(employeename)) 
print("Employee bonus $" + str(bonus))