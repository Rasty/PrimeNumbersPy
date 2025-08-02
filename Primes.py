## Python Prime Number Generator ##

import math

primes = []

def isPrime(Prime):
       if Prime<=1:
           return False
       if Prime==2:
           return True
       for ind in range(2,int(math.sqrt(Prime))+1):
           if Prime%ind==0:
               return False
       return True
for i in range(1,1000):
       if isPrime(i):
           primes.append(i)
if __name__ == "__main__":
 print(primes)

