#import os
# Get current directory
#print(os.getcwd())

# Join paths safely (cross-platform)
#ath =os.path.join(os.getcwd(), 'output.txt')

#Check if file exists
#if os.path.exists('output.txt'):
 #print('File found!')
#
#Using pathlib for modern file handling
#from pathlib import Path
#p = Path('output.txt')
#text = p.read_text() # Read
#p.write_text('Hello!') # Write
try:
number = int(input('Enter a number: '))
result = 10 / number
print(result)
except ZeroDivisionError:
print('Error: Cannot divide by zero!')
except ValueError:
print('Error: Please enter a valid integer!')

