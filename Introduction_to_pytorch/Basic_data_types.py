x = 3
print(type(x)) # Prints "<class 'int'>"
print(x) # Prints "3"
print(x + 1) # Addition; prints "4"
print(x - 1) # Subtraction; prints "2"
print(x * 2) # Multiplication; prints "6"
print(x ** 2) # Exponentiation; prints "9"


# Since there's no C++ operator that increment with x++ we have to use x += 1 instead
x = 3
x += 1
print(x) # Prints "4"
x *= 2
print(x) # Prints "g"
y = 2.5
print(type(y)) # Prints "<class 'float'>"
print(y, y + 1, y * 2, y ** 2) # Prints "2.5 3.5 5.0 6.25"

#Python has another difference from C++, it does not use logical operators like && and ||,
# instead it uses the words "and" and "or".

t = True
f = False
print(type(t)) # Prints "<class'b001'>"
print(t and f) # Logical AND; prints "False"
print(t or f) # Logical OR; prints "Irue"
print (not t) # Logical NOT; prints "False"
print(t != f) # Logical XOR; prints "Irue"

#Strings are pretty close to C++ ones and they have a lot of useful methods.

hello = 'hello'
world = "world"
# String literals can use single quotes
# or double quotes; it does not matter.
print (hello)
# Prints "hello"
print(len(hello)) # String length; prints "5"
hw = hello +' ' + world # String concatenation
print(hw) # prints "hello world"
hw12 = '%s %s %d' % (hello, world, 12) # sprintf style string formatting
print(hw12) # prints "hello world 12"

s = "hello"
print(s.capitalize()) # Capitalize a string; prints "Hello"
print (s.upper())
# Convert a string to uppercase; prints "HELLO"
print (s. rjust (7))
# Right-justify a string, padding with spaces;
#prints " hello"
print (s. replace('1', '(ell)')) # Replace all instances of one substring
# with another; prints "he(ell) (ell)o"
print(' world'.strip()) # Strip leading and trailing whitespace;
# prints "world"

#Lists
xs = [3, 1, 2]
#Create a list
print(xs, xs[2]) # Prints "[3, 1, 2] 2"
xs [2] = 'f00'
print (xs)
print (xs)
x = xs. pop ()
print (x, xs)
# Lists can contain elements of different types
#Prints "[3, 1, 'foo']"
xs. append('bar') # Add a new element to the end of the list
# Prints "[3, 1, 'foo', 'bar']"
# Remove and return the last element of the list
# Prints "bar [3, 1, 'foo']"
xs = [3, 1, 2] # Create a list
print (xs [-1]) # Negative indices count from the end of the list; prints "2"

nums = list (range (5)) # range is a built-in function that creates a list of integers
print (nums) # Prints "LO, 1, 2, 3, 4]"
print (nums [2: 4]) # Get a slice from index 2 to 4 (exclusive);


nums = list(range (5))
print (nums [:]) # Get a slice of the whole list;
#prints "LO, 1, 2, 3, 4]"
print (nums [:-1]) # Slice indices can be negative;
#prints "LO, 1, 2, 3]"
nums [2:4] = [8, 9] # Assign a new sublist to a slice
print (nums) #Prints "LO, 1, 8, 9, 4]"

# Loops
animals = ['cat', 'dog', 'monkey']
for animal in animals:
	print (animal)
	# Prints "cat", "dog", "monkey", each on its own line.

#If we want to access the index of each element within the body of a loop,
# we can use the built-in function enumerate().

animals = ['cat', 'dog', 'monkey']
for idx, animal in enumerate (animals):
	print ('#%d: %s' % (idx + 1, animal))
	# Prints "#1: cat", "#2: dog","#3: monkey", each on its own line
	
#List Comprehensions

nums = [O, 1, 2, 3, 4]
squares = []
for x in nums:
	squares. append (x ** 2)
print (squares) #Prints L0, 1, 4, 9, 16]

#We can simplify the code above just using a list comprehension:
nums = [O, 1, 2, 3, 4]
squares = [x ** 2 for x in nums]
print (squares) # Prints I0, 1, 4, 9, 16]


# Thay can also contain conditions:
nums = [0, 1, 2, 3, 4]
even_squares = [x ** 2 for X in nums if x % 2 == 0]
print (even_squares) # Prints "[0, 4, 16]"

#Dictionaries
d = {'cat': 'cute','dog': 'furry'} # Create a new dictionary with some data
print (d['cat']) # Get an entry from a dictionary;
# prints "cute"
print ('cat' in d) # Check if a dictionary has a given key;
# prints "True"

d = {'cat': 'cute', 'dog': 'furry'} # create a new dictionary with some data 
d ['fish'] = 'wet' # Set an entry in a dictionary 
print (d['fish']) # Prints "wet"

print(d['monkey']) # KeyError: 'monkey' not a key of d 
print (d.get('monkey', 'N/A')) # Get an element with a default; 
# prints "N/A" 
print (d.get('fish', 'N/A')) # Get an element with a default; 
# prints "wet

#Iterate over keys
d = {'person': 2, 'cat': 4, 'spider': 8} 
for animal in d: 
	legs = d[animal] 
	print('A %s has %d legs' % (animal, legs)) 
# Prints "A person has 2 legs", "A cat has 4 legs", "A spider has 8 legs"

# Dictionary Comprehensions
nums = [O, 1, 2, 3, 4] 
even_num_to_square = {x: x ** 2 for x in nums if x % 2 == 0} 
print (even_num_to_square) #Prints "10: 0, 2: 4, 4: 167"

# Sets
animals = {'cat', 'dog'} 
print('cat' in animals) # Check if an element is in a set; 
# prints "True" 
print('fish' in animals) # prints "False" 
animals.add('fish') # Add an element to a set 
print('fish' in animals) # Prints "True"

animals = {'cat', 'dog', 'fish'} 
animals.add('cat') # Adding an element that is already in the set does nothing
print (len (animals)) #Prints "3"
animals.remove('cat') # Remove an element from a set
print (len (animals)) # Prints "2"

#Loops with Sets
animals = {'cat', 'dog', 'fish'} 
for idx, animal in enumerate (animals): 
	print('#/d: %s' % (idx + 1, animal)) #Prints "#1: fish", "#2: dog", "#3: cat"

#Sets Comprehensions
from math import sqrt 
nums = {int (sqrt (x)) for x in range (30)} 
print (nums) # Prints "{0, 1, 2, 3, 4, 5}"

#Tuples
t = (5, 6) #Create a tuple 
d = {(x, * + 1): x for x in range (10)} # Create a dictionary with tuple keys -> { (0, 1): O; (1, 2): 1; ...} 
print(type(t)) # Prints "‹class 'tuple'>"
print (d[t]) #Prints "5"
print (d[ (1, 2)]) #Prints "1"

#Functions
def sign (x): 
	if x > 0: 
		return 'positive' 
	elif x < 0: 
		return 'negative' 
	else: 
		return 'zero' 

for x in [-1, O, 1]: # Prints "negative", "zero", "positive" 
		print (sign (x))

#Aguments in functions
def hello(name, loud=False):
	if loud: 
		print ('HELLO, %s!' % name.upper ()) 
	else: 
		print ('Hello, %s' % name) 
	
hello('Bob') # Prints "Hello, Bob" 
hello('Fred', loud=True) # Prints "HELLO, FRED!"

# Classes
class AbstractGreeter(object): # Constructor 
	def __init__(self, name): 
		pass 
	def greet (self, loud=False): # Instance method 
		pass

# Classes
class Greeter (object): #Constructor 
	def __init__(self, name): 
		self.name = name # Create an instance variable 
		# Instance method 
		def greet (self, loud=False): 
			if loud: 
				print('HELLO, %s!' % self.name.upper()) 
			else: 
				print('Hello, %s' % self.name)
g = Greeter('Fred') # Construct an instance of the Greeter class
g.greet() # Call an instance method;
# prints "Hello, Fred"
g.greet(loud=True) # Call an instance method; 
# prints "HELLO, FRED!"