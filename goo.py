import sys

 

def update_accounts(accounts, transaction):

    type = transaction[2]
    print(type)
    acc = transaction[3]
    print(acc)
    ac2 = transaction[-2]
    print(ac2)
    amt = int(transaction[-1])
    print(amt)

 

    if type == "open":

        accounts[acc] = amt

        return

 

    if type == "deposit":

        if acc in accounts:

            accounts[acc] = accounts[acc] + amt

        else:

            accounts[acc] = amt

        return

 

    if type == "withdraw":

        accounts[acc] = accounts[acc] - amt

        return

 

    if type == "transfer":

  ## Acc = 500 ac2 = 0 Suspecting the prob here

        accounts[acc] = accounts[acc] - amt   

        accounts[ac2] = accounts[ac2] + amt

 

def main(argv):

    if len(argv) != 1:

        raise AttributeError("Wrong number of command-line arguments.")

 

    accounts = {}

    with open(argv[0], "r") as f:

        for line in f:
            print(accounts)
            print(line.split())
            update_accounts(accounts, line.split())

 

    for key in accounts:

        print("balance of " + key + " is " + str(accounts[key]))

 

if __name__ == '__main__':

    main(sys.argv[1:])