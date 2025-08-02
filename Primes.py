## Python Prime Number Generator ##

import math

primes = [2]

def isPrime(Prime):
       if PrimesNumber<=1:
           return False
       for ind in range(3,int(math.sqrt(Prime))+1):
           if Prime%ind==0:
               return False
       return True

for i in range(1,1000):
       if isPrime(i):
           primes.append(i)
if __name__ == "__main__":
 print(primes)

