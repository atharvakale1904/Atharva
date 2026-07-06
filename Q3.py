# student number:C2095971
import re    

def function_renamer(code):
    #func_name_old = [] #defining empty list to save old function names
    function_old_name = [] #defining empty list to save old function names
    
    #func_name_new = [] #defining empty list to save new function names    
    function_new_name = [] #defining empty list to save new function names
    


    char_under = "" #defining an empty string to save the underscores at the start of the function names
    d = {} #defining a dictionary to return the final output
    
    function_old_name = re.findall("def\s.*", code) #finds all function name and appends the list
    
    for i in range(len(function_old_name)): #updating the function names as 'def ' and anything after '(' is not required
        char_under = ""
        function_old_name[i] = function_old_name[i][4:]
        function_old_name[i] = function_old_name[i].split("(", 1)
        function_new = function_old_name[i][0]
        function_old_name[i] = function_new
        for j in function_old_name: #saves all '_' before the function name
            for char in j:
                if char == "_":
                    char_under += char
                else:
                    break
        if any((c in function_new) for c in "_"): #using the title function to capitalize
            function_new = "".join(x for x in function_new.title() if not x.isspace())
            
        if function_new[0] == "": #if function name starts with ''
            function_new = function_new.replace("", "") #replacing '' by ''
            function_new = char_under + function_new #adding the '_' present at the start of the function name back
            
        else: #if function name does not start with an '_'
            function_new = function_new.replace("", "") #replacing '' by ''
            
        if function_new in code: #checking whether the new function name is present in the code
            function_new_name.append(function_old_name[i]) #if present keeps the old name as it is
            
        else:
            function_new_name.append(function_new) #if new function name not present in the code then appends the new function name list
        char_under = "" #reinitializing
        
    for k in range(len(function_old_name)):
        code = re.sub(function_old_name[k], function_new_name[k], code) #changes the old function name with the new one
        d[function_old_name[k]] = {'hash': hash(function_old_name[k]), 'camelcase': function_new_name[k], 'allcaps': function_new_name[k].upper()} #updating the dictionary with old function name, hash code, camelcase name, and allcaps 
    return(d, code) #returning the dictionary and the updated code







### --- IMPORTANT: DO NOT REMOVE OR CHANGE THE CODE BELOW ---
if __name__ == '__main__':
    # Example 1
    testcases = {
        'example 1':
"""
def add_two_numbers(a, b):
  return a + b

print(add_two_numbers(10, 20))
""",
    'example 2' :
"""
def _major_split(*args):
  return (args[:2], args[2:])

def CheckTruth(t = True):
  print('t is', t)
  return _major_split([t]*10)

x, y = _major_split((10, 20, 30, 40, 50))
CheckTruth(len(x) == 10)
"""
    }
    for key, code in testcases.items():
        print(f'--- {key} ---')
        out = function_renamer(code)
        if not isinstance(out, tuple) or len(out)!=2:
            raise TypeError('function_renamer should return a tuple of length 2')
        d, newcode = out
        if not isinstance(d, dict):
            raise TypeError('return argument d should be a dictionary')
        if not isinstance(newcode, str):
            raise TypeError('return argument code should be a string')
        print('d = ', d)
        print('\ncode:')
        print(newcode)
