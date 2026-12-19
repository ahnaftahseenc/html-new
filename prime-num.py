# Python prgrm to chck if a num is prime
# Take input from the user

num = int(input("Enter a number: "))
# chck if number is greater thn 1 (sinces prime r greater thn 1)

if num > 1:
    #loop only up to the sq root for num for efficiency 
    for i in range (2, int(num**0.5) + 1 ):
        #if num is divisible by any num, its nt prime num
        if num % i ==0 :
            print(f"{num} is not a prime number.")
            break
        else:
            #if no divisors were found, the number is prime
            print(f"{num} is a prime number!")

    else:
        #numbers less thn 2 r nt prime
        print(f"{num} isnt a prime number.")