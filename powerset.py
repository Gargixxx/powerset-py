
input("A set with n elements has 2^n subsets. Press enter ")
print(" 3 elemens 2^3 =", 2**3, "subsets")
print(" mak 5 = binary", bin(5)[2:], "selects positions 0 and 2")

n = int(input("Enter number of elements (try 4 or 5): "))
guess = input("How many subsets does a set of " + str(n) + "elements have? ") 
input("each element is in or out - 2 choices per element. press enter")
print(" ", n, "elemtns subsets: ", 2**n, " your guess: ", guess)