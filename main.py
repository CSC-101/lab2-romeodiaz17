# Create a welcome message.
# Input: a name as a string
# Result: a string
def welcome_message(name:str) -> str:
   message = "Hello, " + name + "."

   return message


message = welcome_message("rdiaz52@calpoly.edu")
print(message)


def smallest(n: float, m: float) -> float:
   if n < m:
      return n
   else:
      return m

first = smallest(3, 2)
second = smallest(2, 2)
print()


def function2(a: int, b: int, c: int) -> int:
   if a > b and a > c:
      return a - b
   elif b > c:
      return b + c
   else:
      return 2 * c

answer1 = function2(3, 2, 1)
answer2 = function2(2, 3, 1)
answer3 = function2(2, 1, 3)
print()

#task 4
from typing import Optional


def checked_access(L: list[int], idx: int) -> Optional[int]:
   test = idx >= 0 and idx < len(L)
   if test:
      return L[idx]
   else:
      return None


first1 = checked_access([1, 0, 1], 9)
second1 = checked_access([1, 0, 1], 2)
print()


def length_sum(L: list[str]) -> int:
   if len(L) > 2:
      result = len(L[0]) + len(L[1]) + len(L[2])
   elif len(L) > 1:
      result = len(L[0]) + len(L[1])
   elif len(L) > 0:
      result = len(L[0])
   else:
      result = 0
   return result


first2 = length_sum(["this", "is", "the", "first", "call"])
second2 = length_sum(["second call"])
third2 = length_sum(["another", "call"])
print()


def surprising(L: list[str], other: str) -> list[str]:
   L.append(other.upper())
   return L


words = ["this", "is", "confusing", "code"]
first3 = surprising(words, "avoid")
second3 = surprising(words, "such")


print()