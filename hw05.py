"""
Name: Brook Suzanne Koester
Peers: (add any collaborators)
References: (anything you checked to solve this)
"""

def get_letter():
    """ Add your own Docstring """
    while True:
        letter = input("Give an single uppercase letter: ")
        
        if len(letter) != 1:
            print("Error: it needs to be a single character.")
        elif letter != "A" and letter != "B" and letter != "C":
            print("Error: You provided the wrong character.")
        else:
            return letter

    # remove the default return and add your code

def get_digit():
    """ Add your own Docstring """
    while True:
        digit = input("Give an single number character: ")
        if not digit.isdigit():
            print("Error: You provided the wrong character.")
        elif int(digit) < 1 or int(digit) > 3:
            print("Error: digit needs to be in [1,3].")
        else:
            return digit
    # remove the default return and add your code



def check_pattern(letter, digit, lst):
    """ Add your own Docstring """
     result = ""
    for s in st_list:
        found = False
       
        for i in range(len(s)):
            if s[i] == letter:
                for j in range(i + 1, len(s)):
                    if s[j] == digit:
                        found = True
        if found:
            if result != "":
                result = result + " "
            result = result + s
    print(result)

    # remove the default pass and add your code
    pass


#  The function main is INCOMPLETE, you must finish it
# before you submit
def main ():
    """ gets a letter-num pair and searches inside a list for matches"""

    # The list inside of which we will search the user pair (DO NOT MODIFY)
    # -------------------------------------------------
    st_list = ["@C@2", "@2B", "A3", "C2C2", "AA@1", "@B@33",
    "B@2@", "@@C1", "1B@", "A@@2", "@A3@", "@1@A", "2AA@",
    "1B1B", "333B", "1@CC", "3@@C", "333C"]

    # TODO: Add your calls to get_letter, get_digit, and check_pattern
    # Inside a loop so that:
    #     After printing the results, a prompt appears requiring an input
    #          with the text: "Try Again? (y/n): "
    #     AND
    #          IF the user replies with 'y', the loop continues
    #          IF the user replies with anything else, the loop ends
    # ADD YOUR CODE UNDER THIS LINE
    # -------------------------------------------------

    # Your code Here
   while True:
        letter = get_letter()
        digit = get_digit()
        print("Strings with the pattern:")
        check_pattern(letter, digit)
        again = input("Try Again? (y/n): ")
        if again != "y":
            break    # -------------------------------------------------
    # No need to modify anything Below this line
    print("The End")
    

# Do not modify these two lines
if __name__ == "__main__":
    main()
