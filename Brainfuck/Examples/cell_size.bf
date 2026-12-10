Calculate the value 256 and test if it's zero
If the interpreter errors on overflow this is where it'll happen
++++++++[>++++++++<-]>[<++++>-] # 8; 8; 4
+<[>-< # 1
    Not zero so multiply by 256 again to get 65536
    [>++++<-]>[<++++++++>-]<[>++++++++<-] # 4; 8; 8
    +>[> # 1
        # Print "32"
        ++++++++++[>+++++<-]>+.-.[-]< # 10; 5; 1
    <[-]<->] <[>>
        # Print "16"
        +++++++[>+++++++<-]>.+++++.[-]< # 7; 7; 5
<<-]] >[>
    # Print "8"
    ++++++++[>+++++++<-]>.[-]< # 8; 7
<-]<
# Print " bit cells\n"
+++++++++++[>+++>+++++++++>+++++++++>+<<<<-]>-.>-.+++++++.+++++++++++.<. # 11; 3; 9; 9; 1; 7; 11
>>.++.+++++++..<-.>>- # 2; 7
Clean up used cells.
[[-]<]
