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
      return n             # This statement isnt being evaluated for any of the calls bellow
   else:
      return m

first = smallest(3, 2)   # this will return m which is 2
second = smallest(2, 2)   # this will return m which is 2, this is not a reasonable
# result because 2 is the same value as 2
print()


def function2(a: int, b: int, c: int) -> int:
   if a > b and a > c:
      return a - b     # this statement will be evaluated when a is the biggest number in the call
   elif b > c:
      return b + c     #  this statement will be evaluated when b is the biggest number in the call
   else:
      return 2 * c     #  this statement will be evaluated when c is the biggest number in the call

answer1 = function2(3, 2, 1) # a-b -> 3-2 = 1
answer2 = function2(2, 3, 1) # b +c -> 3 +1 =4
answer3 = function2(2, 1, 3) # 2 * c -> 2 * 3 = 6
print()

#task 4
from typing import Optional


def checked_access(L: list[int], idx: int) -> Optional[int]:
   test = idx >= 0 and idx < len(L)     # test = False for first  test = True for second
   if test:                             # checking if idx is positive and if list is empty
      return L[idx]
   else:
      return None


first1 = checked_access([1, 0, 1], 9)   # This evaluates to None
second1 = checked_access([1, 0, 1], 2)    # This evaluates to L[2]  ->  1
print()


def length_sum(L: list[str]) -> int:
   if len(L) > 2:
      result = len(L[0]) + len(L[1]) + len(L[2]) # This is being evaluated for the first call. result = 4 + 2 + 3
   elif len(L) > 1:
      result = len(L[0]) + len(L[1])  # This is being evaluated for the third call. result = 7 + 4
   elif len(L) > 0:
      result = len(L[0])         # This is being evaluated for the second call. result = 11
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
# words = ["this", "is", "confusing", "code", " AVOID", "SUCH"]
#first = ["this", "is", "confusing", "code", " AVOID", "SUCH"]
# second = ["this", "is", "confusing", "code", " AVOID", "SUCH"]
# this function didnt make a copy of the list so they all got updated which made them all have the same values

print()