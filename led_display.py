# INPUT = 0123456789

# ++++++++++++ OUTPUT ++++++++++++ 

###  #  ###  ###  # #  ###  #    ###  ###  ###
# #  #    #    #  # #  #    #      #  # #  # #
# #  #  ###  ###  ###  ###  ###    #  ###  ###
# #  #  #      #    #    #  # #    #  # #    #
###  #  ###  ###    #  ###  ###    #  ###    #


def display(input: str):
    DIGITS = {
        0: ["###", "# #", "# #", "# #", "###"],
        1: ["  #", "  #", "  #", "  #", "  #"],
        2: ["###", "  #", "###", "#  ", "###"],
        3: ["###", "  #", "###", "  #", "###"],
        4: ["# #", "# #", "###", "  #", "  #"],
        5: ["###", "#  ", "###", "  #", "###"],
        6: ["#  ", "#  ", "###", "# #", "###"],
        7: ["###", "  #", "  #", "  #", "  #"],
        8: ["###", "# #", "###", "# #", "###"],
        9: ["###", "# #", "###", "  #", "  #"]
    }
    numbers = list(input)
    my_final_display = []
    for number in numbers:
        try:
            number = int(number)
            value_display = DIGITS.get(number, None)
            if value_display:
                my_final_display.append(value_display)
        except (ValueError, TypeError):
            print(f"{number} not a number.")
            continue
        
    if my_final_display:
        for x in range(5):
            for item in my_final_display:
                print(item[x], end="  ")
            print()

text = "0123456789"
display(text)