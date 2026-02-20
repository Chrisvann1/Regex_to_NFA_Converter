# Regular Expression to NFA Converter 

## Overview

This program is used to convert regular expressions into Non-deterministic Finite Automata, evaluating user sequences against a given NFA. 

## Features
- Concatentation (implicit)
- Union ( | )
- Star ( * )
- Any character ( . )
- Epsilon transitions for the NFA construction (not for the user input)

## How to Use

- This program accepts the following command line argument

 `` Python3 regEx.py <filename> ``

- User sequences are accessed through the command line 
- '$' : Used to end user prompting for a given NFA

## Required File Structure 
line 1 of txt file (example of alphabet): 

Alphabet = {a,b} 

line 2 of txt file (example of regex):

a*|bba.

## Expected Output Example 

Expr: 0.\*0|11\*0
\>11111110
Accept 
\>0111110
Accept
\>1010
Reject



