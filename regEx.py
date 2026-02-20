from sys import argv
from nfa import NFA, NFANode, EPSILON

#Builds the NFA using the ParseAlphabetLine and ParseRegEx functions
def RegExFileToNFA(filename): 
    with open(filename, 'r') as file: 
        alphabet_line = file.readline().strip()
        regex_line = file.readline().strip()

    alphabet = ParseAlphabetLine(alphabet_line)

    nfa = ParseRegEx(regex_line, alphabet)

    #Return NFA and regex (Need so the user is aware of the
    # regex used to build the nfa)
    return nfa, regex_line

#Parses out the alphabet list from the txt file
def ParseAlphabetLine(alphabet): 
    alphabet_set = set()
    split = alphabet.split("=", 1)
    alphabet_values = split[1].strip()
    for char in alphabet_values: 
        if char not in ('{','}',",","'"): 
            alphabet_set.add(char)

    return alphabet_set 

#Parse RegEx to build NFA
def ParseRegEx(regex, alphabet): 

    #Union
    if '|' in regex:
        i = regex.index('|')
        left = ParseRegEx(regex[:i], alphabet)
        right = ParseRegEx(regex[i+1:], alphabet)

        nfa = NFA() 
        nfa.alphabet = alphabet
        nfa.start = NFANode()
        nfa.start.isStart = True

        #Get rid of old starts 
        left.start.isStart = False
        right.start.isStart = False

        #Epsilon transition to both new NFAs from the new start node 
        nfa.start.nodesConnected[EPSILON] = [left.start, right.start]

        #nfa accept states are all except states from left and right side 
        #of concatentation character
        nfa.accept = left.accept + right.accept
        return nfa


    final_nfa = None 
    i = 0 

    #Loop to evaluate each character in regex (except for "|")
    while i < len(regex):
        char = regex[i]

        #Build NFA for given character
        char_nfa = NFA()
        char_nfa.alphabet = alphabet
    
        #Any Character
        if char == '.':
            char_nfa.setSigma()

        #One Character
        else: 
            char_nfa.setChar(char)

        #Star character
        if i + 1 < len(regex) and regex[i+1] == '*':
            char_nfa.star()
            i += 1 

        #Concatentation (Concat is not needed if there is currently 
        #nothing to concatenate, which the "if" statement accounts for)
        if final_nfa is None: 
            final_nfa = char_nfa
        else: 
            final_nfa.concat(char_nfa)
        
        i += 1 

    return final_nfa




def main(): 
    #Correct use check
    if len(argv) != 2: 
        print("Format: python3 regEx.py <filename>")
        return

    #Takes the file name from the command line arg 
    #and calls the RegExFileToNFA to create the NFA
    filename = argv[1]
    nfa, regex_line = RegExFileToNFA(filename)

    #User interaction
    print(f"Expr: {regex_line}")
    while True:
        user_sequence = input("> ")
        if user_sequence == "$": 
            break 

        if nfa.evalSeq(user_sequence): 
            print("Accept")
        else: 
            print("Reject")
    



main()