import string
import random



def pass_gen(length,capitals,specials,numbers):
    
    password = ""
    
    lowers = string.ascii_lowercase
    uppers = string.ascii_uppercase
    symbols = string.punctuation
    numerals = string.digits
    
    charset_choice = [1,0,0,0]
    min_ones = 1
    if capitals:
        charset_choice[1] = 1
        min_ones += 1
    if specials:
        charset_choice[2] = 1
        min_ones += 1
    if numbers:
        charset_choice[3] = 1
        min_ones += 1

    sum = length - min_ones

    char_numbers = [0,0,0,0]
    remained_range = sum
    for i in range(len(char_numbers)):
        if remained_range > 0:
            char_num = random.randrange(0,remained_range)
            remained_range -= char_num
            char_numbers[i] = char_num + charset_choice[i]

    for i in range(0,len(charset_choice)):
        match i:
            case 0:
                if charset_choice[0]:
                    password += ''.join(random.choices(lowers, k=char_numbers[0]))
                    #print(password)
                    """ for j in range(char_numbers[0]):
                        password += lowers[random.randrange(0,len(lowers))] """
            case 1:
                if charset_choice[1]:
                    password += ''.join(random.choices(uppers, k=char_numbers[1]))
                    #print(password)
                    """for j in range(char_numbers[1]):
                        password += uppers[random.randrange(0,len(uppers))]"""
            case 2:
                if charset_choice[2]:
                    password += ''.join(random.choices(symbols, k=char_numbers[2]))
                    #print(password)
                    """for j in range(char_numbers[2]):
                        password += symbols[random.randrange(0,len(symbols))]"""
            case 3:
                if charset_choice[3]:
                    password += ''.join(random.choices(numerals, k=char_numbers[3]))
                    #print(password)
                    """for j in range(char_numbers[3]):
                        password += numerals[random.randrange(0,len(numerals))]"""

    rem_space = length - len(password)
    for i in range(rem_space):
        password += lowers[random.randrange(0,len(lowers))]
    #print(charset_choice)
    #print(char_numbers)
    return ''.join(random.sample(password, len(password)))

def main_func():
    length = input("Enter the length of password:")
    capitals = input("If you want to have capital letters enter 1 otherwise 0:")
    specials = input("If you want to have special characters enter 1 otherwise 0:")
    numbers = input("If you want to have numbers enter 1 otherwise 0:")
    password = pass_gen(int(length), int(capitals), int(specials), int(numbers))
    print("\n\nHere is you password: ", password)
    print(len(password))


#main_func()

    

