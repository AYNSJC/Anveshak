max = int(input("Primes till: "))

for i in range(1, max + 1):
    prime = True
    print("Value of variable at line 4. is ", prime) 

    for j in range(2, i):
        if i % j != 0:
            prime = True
            print("Value of variable at line 8. is ", prime) 
        else:
            prime = False
            print("Value of variable at line 10. is ", prime) 
            break

    if prime == True:
        print("Value of variable at line 13. is ", prime) 
#