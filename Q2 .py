#STUDENT NUMBER: C2095971
def pluralize(word):
# combined with already plural and noun
#saving each line as an element in the list
    my_list = open("proper_nouns.txt").read().splitlines()
    #definig the dictionary for returing the output
    word_plural_dict = dict()
    #saving the length of the word
    word_len = len(word) 
    #if the string is empty or have only spaces prints empty string
    if word.isspace() or word == "": 
        word_plural_dict["plural"] = word
        word_plural_dict["status"] = "empty_string"
    else:
        #if the given input is in the proper noun text provided prints proper_noun
        if word.lower() in my_list: 
            word_plural_dict["plural"] = word
            word_plural_dict["status"] = "proper_noun"
        else:
            #if the last char of the word is a vowel adds 's' at the end of the word
            last_char = word[-1]
            if last_char.lower() in ["a", "e", "i", "o", "u"]: 
                word += "s"
                word_plural_dict["plural"] = word
                word_plural_dict["status"] = "success"
            #if the last character is 'y' and is not preceded by a consonant removes 'y' and adds 'ies' at the end of the word
            elif last_char.lower() == "y": 
                if word[-2].lower() not in ["a", "e", "i", "o", "u"]:
                    word = word[0:word_len-1] 
                    word += "ies"
                    word_plural_dict["plural"] = word
                    word_plural_dict["status"] = "success"
                #if the last character is 'y' and is preceded by a consonant then adds 's' at the end of the word
                else: 
                    word += "s"
                    word_plural_dict["plural"] = word
                    word_plural_dict["status"] = "success"
            #if the word ends with an 'f' it is repalced with 'ves'
            elif last_char.lower() == "f": 
                word = word[0:word_len-1]
                word += "ves"
                word_plural_dict["plural"] = word
                word_plural_dict["status"] = "success"
            #if the word ends with 'sh', 'ch', or 'z', then 'es' is added at the end of the word
            elif last_char.lower() == "z" or word[-2:].lower() in ["sh", "ch"]: 
                word += "es"
                word_plural_dict["plural"] = word
                word_plural_dict["status"] = "success"
            #if the word ends with an s its already in plural form
            elif last_char.lower() == "s": 
                word_plural_dict["plural"] = word
                word_plural_dict["status"] = "already_in_plural"
            #in any other circumstances an s is added at the end of the word
            else: 
                word += "s"
                word_plural_dict["plural"] = word
                word_plural_dict["status"] = "success"
    return(word_plural_dict)
    

### --- IMPORTANT: DO NOT REMOVE OR CHANGE THE CODE BELOW ---
TEST_CASES = """failure
food
Zulma
injury
elf
buzz
computers
PCs
 
highway
presentation
pouch
COVID-19
adam""".split('\n')

if __name__ == '__main__':

  for test_noun in TEST_CASES:

    print(test_noun,'-->',pluralize(test_noun))
    print('----')


# In[ ]:




