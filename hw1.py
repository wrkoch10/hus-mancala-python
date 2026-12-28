# CS1210: HW1
######################################################################
# Complete the signed() function, certifying that:
#  1) the code below is entirely your own work, and
#  2) you have not shared it with anyone else.
#
# ToDo: Change the word "hawkid" between the two double quote marks to
# match your own hawkid. Your hawkid is the "login identifier" (not
# your email address) that you use to login to all University
# services.
#
def signed():
    return(["wekoch"])

######################################################################
# You will likely require one or more functions from the random module.
from random import *

######################################################################
# Specification: new(N) creates a representation of a fresh Hus board
# consisting of N*4 pits, conceptually arranged in four rows of N pits
# each. Selected pits initially contain 2 playing pieces; the rest are
# empty.
#
# We will represent our board as a list of 4N elements with the
# standard opening layout of tokens in the pits.
#
def new(N):
    '''Return a list representation of a Hus board containing 4*N pits.'''
    return [2] * (N+N//2) + [0] * ((N + N%2)//2) + [2] * (N+N//2) + [0] * ((N + N%2)//2)

######################################################################
# Specification: show(B) produces a string representation of B, a Hus
# board represented as a list of integers.
#
# Although the board B is really just a list of integers, it should be
# conceptually interpreted as four rows of pits, where the ith pit
# contains a number of playing pieces equal to the value of the ith
# element of the list.
#
# We'll index the board representation starting with pit 0 at the
# bottom left and proceeding counter-clockwise through the bottom two
# rows, each with N=len(B)//4 pits. The top two rows will be labeled
# starting from the top left and proceeding counter-clockwise through
# the top two rows. So, for len(B)=32:
#
#   ---------------------------------
#   | 23| 22| 21| 20| 19| 18| 17| 16|
#   ---------------------------------
#   | 24| 25| 26| 27| 28| 29| 30| 31|
#   =================================
# I | 15| 14| 13| 12| 11| 10|  9|  8|
#   ---------------------------------
# O |  0|  1|  2|  3|  4|  5|  6|  7|
#   ---------------------------------
#     a   b   c   d   e   f   g   h
#
# The lower half of the board represents the human player's POV
# ("point of view"). The 'O' and 'I' along with the lower case letters
# across the bottom are used to index the pits in this player's
# "inner" and "outer" rows (below the double line), so, for example,
# 'Id' corresponds to pit 12 (Note: the human player does not need to
# refer to pits in the opponent's rows, which are above the double
# line).
#
# When properly constructed, this function can still be fairly
# compact; review the use of the format() methods for strings from the
# Python documentation (your text documents an older, deprecated,
# version of this method), and recall the combination of the string
# join() method and list comprehensions can be a powerful
# combination. Also, you may wish to explore the chr() function for
# converting integers into alphabetic characters.
#
# Finally, to help in debugging, we'll include a "verbose" mode that
# provides pit indexes in the margins.
#
# Here's an example of how this function would work with the new()
# function above:
#
# >>> print(show(new(5)))
#   ---------------------
#   |  2|  2|  2|  2|  2|
#   ---------------------
#   |  2|  2|  0|  0|  0|
#   =====================
# I |  0|  0|  0|  2|  2|
#   ---------------------
# O |  2|  2|  2|  2|  2|
#   ---------------------
#     a   b   c   d   e   
# 
def show(B, verbose=False):
    '''Returns a formatted string representation of the board B.'''
    Nstring = [str(i) for i in B]
    p = len(B) // 4 #0
    if verbose:
        bottomouter = " O |  " + "|  ".join(Nstring[:p]) + "|  " + "[pits: range(0,{},1)]".format(p) + "\n"#1
        bottominner = " I |  " + "|  ".join(Nstring[p:p*2][::-1]) + "|  " + "[pits: range({},{},-1)]".format(2*p - 1, p - 1) + "\n"  #2
        topinner = "   |  " + "|  ".join(Nstring[p*3:]) + "|  " + "[pits: range({},{},1)]".format(p * 3, p * 4) + "\n" #3
        topouter = "   |  " + "|  ".join(Nstring[p*2:p*3][::-1]) + "|  " + "[pits: range({},{},-1)]".format(3*p - 1, 2*p - 1) + "\n"  #4   
    else:
        bottomouter = " O |  " + "|  ".join(Nstring[:p]) + "| \n" #1
        bottominner = " I |  " + "|  ".join(Nstring[p:p*2][::-1]) + "| \n" #2
        topinner = "   |  " + "|  ".join(Nstring[p*3:]) + "| \n" #3
        topouter = "   |  " + "|  ".join(Nstring[p*2:p*3][::-1]) + "| \n" #4
    dash = "   " + "-" * (p * 4 + 1) + "\n" #5
    equal = "   " + "=" * (p * 4 + 1) + "\n" #6
    column = "     " + "   ".join(chr(97 + i) for i in range(0, p)) #7
    return "{5}{3}{5}{4}{6}{2}{5}{1}{5}{7}".format(p, bottomouter, bottominner, topouter, topinner, dash, equal, column)


######################################################################
# Specification: Given a pit index, player(B, i) returns 0 if the
# specified pit is in player 0's "orbit" (i.e., the lower half of
# board) and 1 if pit is in player 1's "orbit" (i.e., the upper half
# of the board).
#
# Recall B is a 4*N array representing the four rows of the Hus
# board. Assume i is a legal index of B.
#
def player(B, i):
    '''Returns 0 if pit i is in player 0's half, else returns 1.'''
    return 0 if 0 <= i < len(B)//2 else 1


######################################################################
# Specification: Given a pit index, next(B, i) returns the next pit
# index in the appropriate player's "orbit."
#
# Recall B is a 4*N array representing the four rows of the Hus
# board. Assume i is a legal index of B, and feel free to use
# player(B, i) as appropriate.
#
def next(B, i):
    '''Given a pit index i, returns the next pindex in the players orbit.'''
    N = len(B) // 4
    if i < 2 * N:
        return (i + 1) % (2 * N)
    else:
        return 2 * N + ((i + 1 - 2 * N) % (2 * N))



######################################################################
# Specification: Given a pit index, inner(B, i) returns True if it is
# an inner pit. Note that being an inner pit is independent of player;
# it simply reflects if the index is in the innermost rows of the
# board. 
#
# Recall B is a 4*N array representing the four rows of the Hus
# board. Assume i is a legal index of B, and feel free to use
# player(B, i) as appropriate.
#
def inner(B, i):
    '''Returns true if index i is an inner pit of B, false otherwise.'''
    return len(B)//4<= i < len(B)//2 or (len(B)//4)*3 <= i < len(B)

######################################################################
# Specification: outer(B, i) returns the corresponding outer pit for
# any given inner pit i. 
#
# Recall B is a 4*N array representing the four rows of the Hus
# board. Assume i is a legal inner-pit index of B (either player).
#
def outer(B, i):
    '''Returns the correspoonding outer pit to i.'''
    N = len(B) // 4
    if N <= i < 2*N:  
        return N - 1 - (i - N)
    else: 
        return 3*N - 1 - (i - 3*N)

    
######################################################################
# Specification: other(B, i) returns the opponent's corresponding
# inner pit for any given inner pit i. Assumes i is a legal inner pit.
#
# Recall B is a 4*N array representing the four rows of the Hus
# board. Assume i is a legal inner-pit index of B (either player).
#
def other(B, i):
    '''Return the corresponding inner pit to i'''
    return (len(B) + (len(B) // 4 - 1)) - i
    
        


######################################################################
# Specification: clear(B, i) empties pit i and returns the number of
# tokens removed. Assume i is a legal index of B.
#
def clear(B, i):
    '''Empties pit i and returns tokens removed.'''
    first = B[i]
    B[i] = 0
    return first

######################################################################
# Specification: Return a list of pit indexes having at least 2 tokens
# for given board B and player P. Returns the empty list if player P
# has no legal moves remaining. Note: as for player(B, i), P==0
# corresponds to the "lower" player, while P==1 corresponds to the
# "upper" player. So:
#    >>> legal(new(5), 0)
#    [0, 1, 2, 3, 4, 5, 6]
#    >>> legal(new(5), 1)
#    [10, 11, 12, 13, 14, 15, 16]
#
def legal(B, P):
    '''Return list of pits with at least 2 tokens for player P.'''
    if P == 0:
        return [i for i in range(len(B)//2) if B[i] > 1]
    else:
        return [i + len(B)//2 for i in range(len(B) - len(B)//2) if B[i + len(B)//2] > 1]

######################################################################
# Specification: Choose a random legal move for player P from board B;
# returns the index of the selected pit. Relies on implementation of
# legal(). Modifies B, returning a (pit, count) tuple after clearing
# the pit of count tokens.
#
from random import choice
def chooseAutomatic(B, P):
    '''Randomly chooses and clears a legal pit for player P, returns tuple (pit, count).'''
    if not legal(B, P):
        return None
    pit = choice(legal(B, P))
    count = B[pit]
    B[pit] = 0
    return (pit, count)

######################################################################
# Specification: Ask the user (always player P==0) to select a move
# for given board B: returns the selected pit index. Relies on
# implementation of legal(); rejects illegal moves and prompts the
# user to try again.
#
# Note that moves are specified as two-letter strings, where the first
# letter is either I or O (for "inner" or "outer") and the second
# indicates the column. So, for example, 'Oa' indicates the first
# player's home position. Other examples of legal moves include 'Ic',
# 'oE', 'ib' (as long as the board is at least 5 pits wide).
#
# Modifies B and returns a (pit, count) tuple after clearing the pit
# of count tokens. 
#
def chooseManual(B):
    '''Prompt the human player for a move and return (pit index, token count).'''
    while True:
        move = input("Enter your move: ")
        if len(move) != 2:
            print("Invalid format. Use two characters like 'Ia' or 'Ob'.")
            continue
        row = move[0].upper()
        col = move[1].lower()
        col_idx = ord(col) - ord('a')
        N = len(B) // 4 
        if col_idx < 0 or col_idx >= N:
            print("Invalid column. Use letters a to {}.".format(chr(ord('a') + N - 1)))
            continue
        if row == 'O':
            pit = col_idx
        elif row == 'I':
            pit = N + (N - 1 - col_idx)
        else:
            print("Invalid row type. Use 'I' for inner or 'O' for outer.")
            continue
        if pit >= len(B)//2:
            print("That pit belongs to the opponent. Try again.")
            continue
        if B[pit] <= 1:
            print("You must choose a pit with at least 2 tokens.")
            continue
        count = B[pit]
        B[pit] = 0
        return (pit, count)

 
######################################################################
# Specificiation: takes a board, B, and distributes count tokens
# counter-clockwise starting at pit i for player P. Performs capture
# and (recursive) relay sowing as appropriate, and returns total
# number of tokens captured.
#
# This function must be recursive, and should respect the verbose
# flag.
#
# Hint: first, write the function so that it sows correctly, and
# ignores captures. Once you are sure you have done this correctly,
# add capturing from the opponent's inner pit. Only once you are
# convince that's correct, complete the function to consider capturing
# also from the outer pit.
#
# Incorporate reasonable verbose feedback.
#
def sow(B, i, count=0, captured=0, verbose=False):
    '''Sows tokens from pit i counter clockwise around the players side of the board.

       Captures from the opponent's inner and outer pits and continues sowing if the ending pit has more than one token.
       
       Returns total tokens captured.'''
    pitindex = i
    if count == 0:
        count = clear(B, i)
        if count == 0:
            return captured

    for i2 in range(count):
        pitindex = next(B, pitindex)
        B[pitindex] += 1
    if B[pitindex] == 1:
         if verbose:
             print(f"Landed on empty bin {pitindex}")
         return captured
    if inner(B, pitindex):
        oppinn = other(B, pitindex)
        if B[oppinn] > 0:
             captured += B[oppinn]
             B[pitindex] += B[oppinn]
             B[oppinn] = 0
             outind = outer(B, oppinn)
             if B[outind] > 0:
                 captured += B[outind]
                 B[pitindex] += B[outind]
                 B[outind] = 0
    if B[pitindex] > 1:
        if verbose:
            print(f"Landed on bin {pitindex} [{B[pitindex]} + 0]: resowing.")
        return sow(B, pitindex, clear(B, pitindex), captured, verbose)
    return captured




######################################################################
# Game driver. Flag verbose to see inner workings. Returns None.  The
# only thing you need to do here is provide a reasonable doc string.
#
def play(N=8, verbose=False):
    '''Runs a game of Hus.'''

    # Create new board of specified size.
    B = new(N)

    # Turn counter (determines which player moves next). The human
    # player always gets to go first.
    player = 0
    # Keep track of captures.
    captures = [0, 0]

    while(legal(B, player)):
        # Show the board and announce who is up next.
        print(show(B, verbose))
        if player == 0:
            (pit, count) = chooseManual(B)
        else:
            (pit, count) = chooseAutomatic(B, player)
        print("Player {} chooses pit {}".format(player, pit))
        # Execute the move.
        captures[player] += sow(B, next(B, pit), count, verbose=verbose)
        print("End of turn: current score is {}\n".format(captures))
        # Advance to next player.
        player = (player+1)%2
    else:
        print("Player {} loses!".format(player))

    # Print final score.
    print("Congratulations player {}!".format((player+1)%2))
    print(show(B))
    print("Final balance: {}".format(captures))

