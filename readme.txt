 # how python code runs
 python code runs line by line (interpreter-based)
 no need to compile manually - interpreter handle it 
 each line is converted into bytecode and python virtual machines handles it.
 if errors occurs in any line, then execution stops. interpreter execute code line by line.
 # variables and memory concept
 variable= name that stores value in memory 
 In python, variables are used to store data that can be referenced and manipulated during program exection.
 python automatically decides a data type.
 variables are referenc pointing to memory objects.
 use id() to check memory location:
 print(id(x))
we can assign any kind of value to variables, but constant value are always same
 # pyhton character set 
 letters- A-Z or a-z 
 digits-0 to 9
 special symbol- (-+=*) ...etc 
 whitespace- Blank space,tab,carriage, newline,formfeed
 others characters- pytho can process ASCII and unicode character as part of data or literals
 # rules for identifiers
 1. identifiers can be of uppercase and lowercase letters, digits or an underscore(_)
 2. an identifiers can not start with digits. so while variable1 is valid, 1variable is not valid.
 3. we cant use special symbols like !@#$%^&* etc in our identifiers.
 4. identifiers can of any length
 5. identifiers should be simple, short and meaningful.
6. we shouldnot decalare variable type in python. 
7. we can see type of variable using type function
# keywords- keywords are reserved word in python
1. we cannot use keywords as identifiers or variables.
and, as, assert,class,break,continue, def, del, elif, else, except, finally,False, True, for, from ,global, if, import, in, is, lamda, noniocal, None, not, or, pass, raise, return, try,with, while, yield.
2. python language is case sensative language.

# comments in python
single comments- #
multiline comments- """ ......""'
shorcut in vscode ctrl+\

#ooperators
1. an operators is a symbol that performs a certain operations between operands.
airthematic operators (+,-,*,=,%**)
relational operators(==,!=,>,<,>=,<=)
Assignment operators(=,+=,-=,/=,%=,**=)
logical operators( not, and, or)
not operator give value opposite to operand. it works in single operand.

# type casting and type conversion
 1. type casting helps to convert similar kind of data type to another data type. like we can convert integer number into "2" into float using a = float ("2"). this will change this string 2 into float number.
  # input in python 
  1. input helps to get value from a users, while program is running then it will ask for users or programmer to enter certain things.
 #strings





