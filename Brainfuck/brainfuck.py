# Brainfuck/brainfuck.py
# From Computer Science from Scratch
# Copyright 2024 David Kopec
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
# http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
from pathlib import Path


# The Brainfuck interpreter.
class Brainfuck:
        # An interpreter will contain, at the bare minimum, the following three pieces:
            # - Tokenizer ("lexer")
                # Separates original code into the smallest possible constructs of the language, called
                # tokens.
            # - Parser
                # Looks at the tokens and determines their meaning. (Typically) builds an abstract syntax tree
                # to explain the relationships between the tokens.
            # - Runtime Environment
                # Processes the tree and executes the operations.

    def __init__(self, file_name: str | Path):
        # Open text file and store in instance variable
        with open(file_name, "r") as text_file:
            self.source_code: str = text_file.read()

    # Combines the responsibilities of the tokenizer, parser, and the runtime environment into a
    # single method.
    def execute(self):
        # Setup state

        # An array that mimics the ticket tape. Each cell may be empty or contain a single
        # character, in this case an unsigned integer.
        # Keep in mind that Brainfuck only reads and writes (raw) integers and converts
        # the integer with the "." command into
        # Also, the max "ticket tape" length (size). A true turning machine
        # would have an infinitely long tape (or array).
        cells: list[int] = [0] * 30000

        # The cell index maintains an index that is manipulated by the following two
        # instructions: "<" and ">".
        # Why is it important?
        # The cell index controls loops.
            # If the instruction index hits a closing bracket:
                # If the cell index is nonzero, the instruction index returns to the opening bracket;
                # restarts the loop.
            # If the instruction index hits an opening bracket:
                # If the cell index is zero, the instruction index moves to the closing bracket;
                # skips over the loop.
        cell_index = 0

        # The instruction index maintains the index that contains the current instruction.
        # Unless the instruction is a bracket and the cell index conditions are met,
        # the instruction index is always incremented by 1 after an instruction is executed.
        instruction_index = 0
        # Keep going as long as there are potential instructions left
        while instruction_index < len(self.source_code):
            instruction = self.source_code[instruction_index]
            match instruction:
            # Brainfuck has the following 8 commands... operating as a
            # Turing machine, thus the language can be used to write any (computer) algorithm.
            # Just a theory vs real-life pushing-up-glasses note:
            # A pure turing machine requires an infinitely long ticket tape (array).
            # Since a real turing machine will always have a memory cap, the term
            # "Linear Bounded Automata" is used to indicate a restricted turing machine.

                # Moves one cell to the right.
                case ">":
                    cell_index += 1
                # Moves one cell to the left.
                case "<":
                    cell_index -= 1
                # Increments current cell.
                case "+":
                    cells[cell_index] = clamp0_255_wraparound(cells[cell_index] + 1)
                # Decrements current cell.
                case "-":
                    cells[cell_index] = clamp0_255_wraparound(cells[cell_index] - 1)
                # Prints the value of current cell.
                # The operation acts as an interpreter; the raw* integer value is converted into its
                # ASCII equivalent. (The element itself IS NOT altered.)
                # *Raw - uninterpreted, untyped**
                # ** !!! Personal note: Use these terms in relation to the layer of abstraction you
                # are working on or you'll sound like a dumbass !!!
                case ".":
                    print(chr(cells[cell_index]), end='', flush=True)
                # Reads value of current cell.
                case ",":
                    cells[cell_index] = clamp0_255_wraparound(int(input()))
                # If the cell is zero, moves to the associated closing bracket.
                case "[":
                    if cells[cell_index] == 0:
                        instruction_index = self.find_bracket_match(instruction_index, True)
                # If the cell is nonzero, moves to the associated opening bracket.
                case "]":
                    if cells[cell_index] != 0:
                        instruction_index = self.find_bracket_match(instruction_index, False)
            instruction_index += 1

    # Find the location of the corresponding bracket to the one at *start*
    # If *forward* is true go to the right looking for a matching "]"
    # Otherwise do the reverse
    def find_bracket_match(self, start: int, forward: bool) -> int:
        # Book touches on it, just could use stack, obviously.
        # Also, one could cache the locations to improve performance.
        # (But, what is the ideal way to do this? Hm... just a map where the
        # opening bracket's index is the key and the closing bracket's index is the value?
        # One should never experience a collision given the circumstances... But is it overkill?)
        in_between_brackets = 0
        direction = 1 if forward else -1
        location = start + direction
        start_bracket = "[" if forward else "]"
        end_bracket = "]" if forward else "["
        while 0 <= location < len(self.source_code):
            if self.source_code[location] == end_bracket:
                if in_between_brackets == 0:
                    return location
                in_between_brackets -= 1
            elif self.source_code[location] == start_bracket:
                in_between_brackets += 1
            location += direction
        # Didn't find a match
        print(f"Error: could not find match for {start_bracket} at {start}.")
        return start

# Simulate a 1 byte unsigned integer
# Mimics Brainfuck's cell value limitation.
# "Python's int type is of arbitrary precision..."
    # Python's int type cannot overflow, just continues to grab more bytes.
        # (Isn't that kinda dangerous?)
        # Well, it did pose an issue until a size limit was implemented (4300 digits).
def clamp0_255_wraparound(num: int) -> int:
    # 8-bit unsigned integers return to 0 after exceeding 255.
#     if  num > 255 or num < 0:
#         returnNum = abs(num) % 255
# #         print(type(returnNum)) # This is just an int, right?? Otherwise it wouldn't return...
# #         # But, it expands causing the test_cell_size failure... yeah?
# #         # I'm guessing that's what is going on.
# #         print(returnNum.bit_length())
# #         # 256's length is 1
# #         #
# #         print(returnNum)
# #         return returnNum
#         print(num.bit_length())
#         return num
#     else:
#         print(num.bit_length())
#         return num

#     if num > 255:
# #         print(num.bit_length())
#         return 0 # 33
#     elif num < 0:
# #         print(num.bit_length())
#         return 255
#     else:
# #         print(num.bit_length())
#         return num


# Two tests currently failing:

# FF..
# ======================================================================
# FAIL: test_beer (__main__.BrainfuckTestCase.test_beer)
# ----------------------------------------------------------------------
# Traceback (most recent call last):
#   File "/Users/ghostbaby/Code/Personal/ComputerScienceFromScratch/tests/test_brainfuck.py", line 60, in test_beer
#     self.assertEqual(program_output, expected)
# AssertionError: '99 B[23 chars]all\n\nTake one down and pass it around\n98 Bo[10000 chars]\n\n' != '99 B[23 chars]all\n99 Bottles of beer\nTake one down and pas[11772 chars]\n\n'
# Diff is 12642 characters long. Set self.maxDiff to None to see it.
#
# ======================================================================
# FAIL: test_cell_size (__main__.BrainfuckTestCase.test_cell_size)
# ----------------------------------------------------------------------
# Traceback (most recent call last):
#   File "/Users/ghostbaby/Code/Personal/ComputerScienceFromScratch/tests/test_brainfuck.py", line 54, in test_cell_size
#     self.assertEqual(program_output, expected)
# AssertionError: '32 bit cells\n' != '8 bit cells\n'
# - 32 bit cells
# ? ^^
# + 8 bit cells
# ? ^

# All tests pass if clamp0_255_wraparound(num: int) -> int is returned to the
# original version. Hm...

# I think my OS update pointed `python3` to 3.9.whatever and now breaks on line 68, because of match.
# So, I need to fix that before I do anything else.

# Hm... okay. `brew list --versions | grep "^python"`
# Lists a python version greater than 3.10.whatever
# So that's fine.
# homebrew binaries are the first directory listed on PATH
# So, just manually calling the correct version. Whatever. ("homebrew doesn't' let you link python3?")


# Just put chains on my tires; was dumb and didn't put on gloves.
# Don't have lava soap.
# I smell and look like I've been working on my car all day.
# (¬_¬)
# But, winter weather advisory! The snowflakes are so big.
# Lost power for a second... and again. Just going to push and get ready for an outage.
