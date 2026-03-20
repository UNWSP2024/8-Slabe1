# Program #2: Word Separator
# Write a program that accepts as input a sentence in which all of the words are run together, 
# but the first character of each word is uppercase.  
# Convert the sentence to a string in which the words are separated by spaces, 
# and the first word starts with an uppercase.  
# For example the string "StopAndSmellTheRoses" would be converted to "Stop and smell the roses."

# Start your changes on line 13

def word_separator(sentence):
    mysentence = sentence + 'A'
    length = len(mysentence)
    
    segments = []
    prevx = 0
    for x in range(length):
        if mysentence[x].isupper():
            word = mysentence[prevx:x]
            if prevx == 0:
                firstSegment = word
            else:
                segments.append(word)
            prevx = x
    
    new_sentence = firstSegment + " " + " ".join(segments).lower() + "."

    return new_sentence.strip()

# Example usage
if __name__=="__main__":
    sentence = input("Input a sentence without spaces: ")

    new_sentence = word_separator(sentence)

    print(new_sentence)
