#reading a file from external file of python file
#reading, opening, closing file opearions
"""

open("dictionaries.txt", "r")       #reading a file

open("dictionaries.txt", "w")       #writing a file

open("dictionaries.txt", "a")       #appending a file = we can only add information in file 

open("dictionaries.txt", "r+")      #reading and writing a file both

"""

python_file = open("python.txt", "r")
print(python_file.readline())
python_file.close()  #always close file after opening it

python_file = open("python.txt", "a")
print(python_file.write("sanket - psychology"))
python_file.close()  
