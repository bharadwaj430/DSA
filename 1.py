"""
Topic: Sieve of Eratosthenes

Problem: Given an integer N, find all prime numbers between 1 and N and return their count.

Input: n=30



"""
def prime_count(n):
  count = 0 
  for num in range(2,n+1):
    prime = True

    for i in range(2,num):
      if num % i == 0 :
        prime = False
        break
    if prime :
      count +=1
      print(num)
  return count


n = 30
print("total prime no:", prime_count(n))

