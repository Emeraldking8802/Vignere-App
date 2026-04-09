'''
made by hayden dunn, no unorigal source was used where not marked
'''
#---------Imports--------
import random

#---------variables-------



#----alphabets--------
def testingdocument():
    return "A microprocessor is a small yet powerful electronic component that serves as the central unit in computing devices. It is responsible for carrying out instructions provided by software programs, enabling various tasks such as calculations, decision-making, and communication between different parts of a system. To understand microprocessors, it is helpful to explore their history, structure, functions, and impact on modern technology. Historical Background The development of microprocessors can be traced back to the early advancements in computing. Before their invention, computers were built using large circuits that required significant space and consumed high amounts of energy. These systems relied on vacuum tubes, which were later replaced by transistors, leading to the creation of more compact and efficient circuits. The birth of the microprocessor occurred when engineers found a way to integrate multiple functions of a computing system into a single chip. This development revolutionized the field of electronics by making computers smaller, faster, and more accessible to a broader audience. Over the decades, microprocessors have evolved to become more powerful, enabling advancements in fields such as artificial intelligence, automation, and communication. Structure of a Microprocessor A microprocessor consists of several key components that work together to execute instructions efficiently. At its core, it contains an arithmetic and logic unit, a control unit, and registers for temporary data storage. The arithmetic and logic unit is responsible for performing mathematical operations as well as logical comparisons. It enables a microprocessor to process numerical data and make decisions based on given conditions. This component plays a crucial role in tasks such as calculations, data analysis, and processing signals from external sources. The control unit acts as the command center of a microprocessor. It interprets instructions from programs and directs other components to execute tasks in the correct sequence. This part ensures that operations follow a structured flow, preventing errors and maintaining efficiency. Registers serve as temporary storage locations within a microprocessor. They hold data that is actively being used during processing. By storing data in registers, a microprocessor can quickly access essential information without having to retrieve it from slower storage systems. Functions and Operations Microprocessors operate by following a cycle that consists of fetching, decoding, and executing instructions. These steps occur continuously as long as a system is running, allowing the processor to handle numerous tasks in rapid succession. During the fetching stage, a microprocessor retrieves an instruction from memory. This instruction is then sent to the control unit for interpretation. Once decoded, the processor determines what actions are required and proceeds with executing the command. The execution phase involves carrying out the instruction using the arithmetic and logic unit or other components within the processor. Depending on the type of instruction, this may involve performing a calculation, moving data between registers, or communicating with external devices. Microprocessors also include caching mechanisms that enhance efficiency by storing frequently used instructions. This reduces the need to repeatedly fetch data from slower memory sources, improving overall performance. Advancements and Impact Since their invention, microprocessors have undergone significant improvements in terms of speed, efficiency, and capabilities. Early models were limited in processing power, but continuous advancements have led to highly sophisticated designs capable of handling complex computations. One major development is the introduction of multiple cores within a single processor. This allows a microprocessor to perform several tasks simultaneously, greatly increasing efficiency. By distributing workloads across multiple cores, modern processors achieve greater speed and responsiveness. Another notable advancement is energy efficiency. As demand for portable devices has increased, manufacturers have focused on developing processors that consume less power while maintaining high performance. This has led to innovations in battery-operated devices such as smartphones, tablets, and embedded systems. Microprocessors have also played a crucial role in artificial intelligence and automation. Their ability to process large amounts of data quickly has enabled breakthroughs in machine learning, robotics, and smart technologies. These advancements continue to shape industries such as healthcare, transportation, and entertainment. Future Possibilities The evolution of microprocessors shows no signs of slowing down. Researchers and engineers are exploring new technologies such as quantum computing, which has the potential to revolutionize the way information is processed. Additionally, developments in materials and manufacturing techniques are paving the way for even smaller and more efficient processors. The integration of artificial intelligence into microprocessors is another exciting prospect. With specialized processors designed for neural networks, future computing systems may become even more capable of learning and adapting to new challenges. As technology continues to advance, microprocessors will remain at the heart of innovation. Their ability to process information rapidly and efficiently ensures that they will play a key role in shaping the future of computing and digital systems. Conclusion Microprocessors are fundamental components in modern computing, enabling the operation of a vast range of devices and systems. Their development has transformed industries, making computing more efficient and accessible. By understanding their structure, functions, and impact, it becomes clear that microprocessors are among the most significant technological advancements in history. As research and innovation continue, they will undoubtedly play an even greater role in shaping the future of technology and human progress."
def frequencytestingdocument():
    return "zjqxxkkkkkkkvvvvvvvvvvvbbbbbbbbbbbbbbbppppppppppppppppppggggggggggggggggggggwwwwwwwwwwwwwwwwwwwwwyyyyyyyyyyyyyyyyyyyyfffffffffffffffffffffffmmmmmmmmmmmmmmmmmmmmmmmmmcccccccccccccccccccccccccccuuuuuuuuuuuuuuuuuuuuuuuuuuuulllllllllllllllllllllllllllllllllllllllldddddddddddddddddddddddddddddddddddddddddddhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrsssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnniiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiioooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaattttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttteeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee"
Alphabet="abcdefghijklmnopqrstuvwxyz"
CapitalAlphabet="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
ReversedAlphabet="zyxwvutsrqponmlkjihgfedcba"
CapitalReversedAlphabet="ZYXWVUTSRQPONMLKJIHGFEDCBA"
FrequencyofAlphabet=[8.34,1.54,2.73,4.14,12.60,2.03,1.92,6.11,6.71,0.23,0.87,4.24,2.53,6.80,7.70,1.66,0.09,5.68,6.11,9.37,2.85,1.06,2.34,0.20,2.04,0.06]
#------chiphers functions-------

def selectionsort(arr2):
    arr=arr2
    changes=[]
    numTemp=0
    for aTemp in arr:
        changes.append(numTemp)
        numTemp+=1
    n = len(arr)
    for aTemp in range(n - 1):
        min_idx = aTemp
        for bTemp in range(aTemp + 1, n):
            if arr[bTemp] < arr[min_idx]:
                min_idx = bTemp
        arr[aTemp], arr[min_idx] = arr[min_idx], arr[aTemp]
        changes[aTemp], changes[min_idx] = changes[min_idx], changes[aTemp]
    return [arr,changes]
#end selectionsort

#taken from selectionsort
def selectionsortdirected(arr2,changes2):
    arr=arr2
    changes=changes2
    n = len(arr)
    for aTemp in range(n - 1):
        min_idx = aTemp
        for bTemp in range(aTemp + 1, n):
            if arr[bTemp] < arr[min_idx]:
                min_idx = bTemp
        arr[aTemp], arr[min_idx] = arr[min_idx], arr[aTemp]
        changes[aTemp], changes[min_idx] = changes[min_idx], changes[aTemp]
    return changes
#end selctionsortdirected

def selectionsortwithdirected(data1,data2):
    outputTemp=[[],[]]
    data1Temp=data1
    data2Temp=data2
    outputTemp[0]=selectionsort(data1)
    data2Temp2=selectionsortdirected(data2Temp,outputTemp[0][1])
    for aTemp in outputTemp[0][1]:
        outputTemp[1].append(data2Temp[aTemp])
    return outputTemp
#end selectionsortwithdirected

def reverse(phraseTemp):
    aTemp=(list(phraseTemp))[::-1]
    return aTemp
#end reverse

def checkIfIn(letterTemp, AlphabetTemp):
    for aTemp in AlphabetTemp:
        if aTemp==letterTemp:
            return True
    return False
#end checkIfIn

def changeLetter(letterTemp, AlphabetTemp, placestomoveTemp):
    placeTemp=0
    for i in AlphabetTemp:
        if i == letterTemp:
            placeTemp=findLetter(letterTemp, AlphabetTemp)
            placeTemp+=int(placestomoveTemp)
            while placeTemp>=len(list(AlphabetTemp)):
                placeTemp=placeTemp-len(list(AlphabetTemp))
            while placeTemp < 0:
                placeTemp=placeTemp+len(list(AlphabetTemp))
            return str(AlphabetTemp[placeTemp])
    return letterTemp
#end changeLetter

def findLetter(letterTemp, AlphabetTemp):
    #if letter is not in alphabet it will break
    numinalphaTemp=0
    while numinalphaTemp>-1:
        if numinalphaTemp>=len(list(AlphabetTemp)):
            print("somethings breaking in find letter because the letter isnt in the temporary alphabet")
            print("num is: "+str(numinalphaTemp))
            print("alphabet is: "+str(AlphabetTemp))
            print("letter is: "+str(letterTemp))
        if letterTemp==(list(AlphabetTemp))[numinalphaTemp]:
            return numinalphaTemp
        else:
            numinalphaTemp+=1
#end findLetter

def getLetter(placeTemp, AlphabetTemp):
    outputTemp=list(AlphabetTemp)
    return str(outputTemp[placeTemp])
#end getLetter

#------Encryptions---------

def CaesarEncrypt(PhraseTemp, ShiftTemp):
    outputTemp=""
    for i in list(PhraseTemp):
        outputTemp+=changeLetter(i, Alphabet, ShiftTemp)
    return outputTemp
#end CaesarEncrypt

def CaesarDecrypt(PhraseTemp, ShiftTemp):
    outputTemp=""
    for i in list(PhraseTemp):
        outputTemp+=changeLetter(i, Alphabet, ShiftTemp*-1)
    return outputTemp
#end CaesarDecrypt

def VignereEncrypt(PhraseTemp, keyTempTemp):
    keyTemp = "".join([bTemp.lower() for bTemp in keyTempTemp if checkIfIn(str(bTemp).lower(), Alphabet)])
    if not keyTemp:
        raise ValueError("Key must contain at least one valid alphabetic character.")
    
    outputTemp = ""
    shiftTemp = 0
    listKeyTemp = list(keyTemp)
    
    for aTemp in list(PhraseTemp):
        if checkIfIn(str(aTemp).lower(), Alphabet):
            outputTemp += changeLetter(aTemp.lower(), Alphabet, findLetter(listKeyTemp[shiftTemp], Alphabet))
            shiftTemp = (shiftTemp + 1) % len(listKeyTemp)  # Cycle the key
        else:
            outputTemp += aTemp  # Preserve non-alphabetic characters
    return outputTemp
#end VignereEncrypt

def VignereDecrypt(PhraseTemp, keyTempTemp):
    keyTemp = "".join([bTemp.lower() for bTemp in keyTempTemp if checkIfIn(str(bTemp).lower(), Alphabet)])
    if not keyTemp:
        raise ValueError("Key must contain at least one valid alphabetic character.")
    
    outputTemp = ""
    shiftTemp = 0
    listKeyTemp = list(keyTemp)
    
    for aTemp in list(PhraseTemp):
        if checkIfIn(str(aTemp).lower(), Alphabet):
            outputTemp += changeLetter(aTemp.lower(), Alphabet, -findLetter(listKeyTemp[shiftTemp], Alphabet))
            shiftTemp = (shiftTemp + 1) % len(listKeyTemp)  # Cycle the key
        else:
            outputTemp += aTemp  # Preserve non-alphabetic characters
    return outputTemp
#end VignereDecrypt

def Atbash(PhraseTemp):
    outputTemp=""
    for aTemp in PhraseTemp:
        if checkIfIn(aTemp, Alphabet)==True:
            placeTemp=findLetter(aTemp, ReversedAlphabet)
            outputTemp+=getLetter(placeTemp, Alphabet)
        else:
            outputTemp+=aTemp
    return outputTemp
#end Atbash

def WeaveEncrypt(message1, message2):
    """
    Weaves two messages together by alternating characters from each message.
    If one message is longer, the remaining characters are appended at the end.
    """
    outputTemp = ""
    length = max(len(message1), len(message2))
    
    for i in range(length):
        if i < len(message1):
            outputTemp += message1[i]
        if i < len(message2):
            outputTemp += message2[i]
    
    return outputTemp
#end WeaveEncrypt

def WeaveDecrypt(message):
    """
    Decrypts a message that was woven together by alternating characters from two messages.
    Assumes the two messages are of equal length or the first message is longer.
    """
    mid = len(message) // 2
    message1 = message[:mid]
    message2 = message[mid:]
    
    outputTemp = ""
    length = max(len(message1), len(message2))
    
    for i in range(length):
        if i < len(message1):
            outputTemp += message1[i]
        if i < len(message2):
            outputTemp += message2[i]
    
    return outputTemp
#end WeaveDecrypt

#-------Deciphers-----------

def count_words_in_list(message, word_list):
    """
    Counts the number of words from the word_list that appear in the message.
    """
    count = 0
    message_words = message.lower().split()  # Split the message into words
    for word in word_list:
        if word.lower() in message_words:
            count += 1
    return count
#end count_words_in_list

def seperateatN(message, N):
    if N <= 0:
        raise ValueError("N must be greater than zero.")
    if not message:
        return []
    nat = 0
    outputTemp = [[] for _ in range(N)]
    for aTemp in message:
        outputTemp[nat].append(aTemp)
        nat = (nat + 1) % N
    return outputTemp
#end seperateatN

def mix(messages):
    N=len(messages)
    totallength=0
    for aTemp in messages:
        for bTemp in aTemp:
            totallength+=1
    nat=0
    outputTemp=[]
    natinnat=0
    for aTemp in range(totallength):
        outputTemp.append([messages[nat]])
        nat+=1
        if nat==totallength:
            nat=0
        natinnat+=1
    return outputTemp
#end mix

def findAmountOfValids(message, AlphabetTemp):
    amountTemp=0
    for aTemp in message:
        if checkIfIn(aTemp, AlphabetTemp)==True:
            amountTemp+=1
    return amountTemp
#end findamountofvalids

def findFrequency(message):
    alphabeticfrequencyTemp=[0]
    for bTemp in Alphabet:
        alphabeticfrequencyTemp.append(0)
    for aTemp in message:
        if checkIfIn(aTemp, Alphabet)==True:
            alphabeticfrequencyTemp[findLetter(aTemp, Alphabet)]+=1
    return alphabeticfrequencyTemp
#end findFrequency

def findDifference(messagefrequencyTemp, message2frequencyTemp):
    letteratTemp = 0
    outputTemp = 0.0
    for aTemp in message2frequencyTemp:
        difference = aTemp - messagefrequencyTemp[letteratTemp]
        if difference < 0:
            difference *= -1
        outputTemp += difference
        letteratTemp += 1
    return outputTemp
#end findDifference

def DecipherCaesar(message):
    listofdifferencesTemp = []
    bestletters = []
    for aTemp in range(len(Alphabet)):
        decryptedMessageTemp = CaesarDecrypt(message, aTemp)
        differenceTemp = findDifference(findFrequency(decryptedMessageTemp), FrequencyofAlphabet)
        listofdifferencesTemp.append(differenceTemp)
        bestletters.append(getLetter(aTemp, Alphabet))
    sortedResults = selectionsortwithdirected(listofdifferencesTemp, bestletters)
    return sortedResults[0], [findLetter(aTemp, Alphabet) for aTemp in sortedResults[1]]
#end DecipherCaesar

def DecipherVignereWithKeyLength(messageTemp, keylengthTemp):
    mostlikelylettersforeachletter=[]
    for aTemp in range(keylengthTemp):
        mostlikelylettersforeachletter.append([])
    keyTemp = ""
    cipherPartsTemp = seperateatN(messageTemp, keylengthTemp)
    for aTemp in range(keylengthTemp):
        partTemp = cipherPartsTemp[aTemp]
        partStringTemp = "".join(partTemp)
        decipherResultTemp = DecipherCaesar(partStringTemp)
        if not decipherResultTemp[1]:  # Handle cases where no valid shift is found
            raise ValueError(f"Failed to decipher Caesar for part {aTemp}: {partStringTemp}")
        bestShiftTemp = decipherResultTemp[1][0]
        for bTemp in range(len(Alphabet)):
            mostlikelylettersforeachletter[aTemp].append(getLetter(decipherResultTemp[1][bTemp], Alphabet))

        keyLetterTemp = getLetter(bestShiftTemp, Alphabet)
        keyTemp += keyLetterTemp

    decryptedMessageTemp = VignereDecrypt(messageTemp, keyTemp)
    outputTemp = [decryptedMessageTemp, keyTemp, mostlikelylettersforeachletter]
    return outputTemp
#end DecipherVignereWithKeyLength

def DecipherVignere(message, keylengthTemp, word_list):
    """
    Deciphers a Vigenère-encrypted message by iteratively refining the key
    until the decrypted message contains the most matches with the given word list.
    """
    # Get initial guesses for the key using DecipherVignereWithKeyLength
    guesses = DecipherVignereWithKeyLength(message, keylengthTemp)
    current_key = guesses[1]  # Start with the best initial key guess
    best_decrypted_message = guesses[0]
    best_key = current_key
    best_word_count = count_words_in_list(best_decrypted_message, word_list)

    # Iteratively refine the key
    for iteration in range(100):  # Limit iterations to prevent infinite loops
        improved = False
        for i in range(len(current_key)):
            original_letter = current_key[i]
            for letter in Alphabet:
                # Try replacing the current key letter with a new letter
                temp_key = list(current_key)
                temp_key[i] = letter
                temp_key = "".join(temp_key)

                # Decrypt the message with the new key
                decrypted_message = VignereDecrypt(message, temp_key)

                # Count the number of words from the list in the decrypted message
                word_count = count_words_in_list(decrypted_message, word_list)

                # If the new key improves the word count, update the best key
                if word_count > best_word_count:
                    best_word_count = word_count
                    best_key = temp_key
                    best_decrypted_message = decrypted_message
                    improved = True

        # If no improvement was made in this iteration, stop refining
        if not improved:
            break

        # Update the current key for the next iteration
        current_key = best_key

    return best_decrypted_message, best_key
#end DecipherVignere


#---------main stuff--------
# Test case
messageWithCorrectFrequency = frequencytestingdocument()
message="hello my name is Bob and am a student at an academy and i am in tenth grade and i am sixteen years old i am so cool as well and haydens friend"
print(CaesarDecrypt(message, 23))
key = "key"

# Encrypt the message 
encrypted_message = VignereEncrypt(message, key)
print("Encrypted Message:", encrypted_message)

# Decipher the message using DecipherVignereWithKeyLength
deciphered_result = DecipherVignere(encrypted_message, len(key), ["that", "the", "a", "and", "to", "is", "in", "of", "for", "on", "with"])
recovered_message = deciphered_result[0]
recovered_key = deciphered_result[1]

# Print results
print("Recovered Message:", recovered_message)
print("Recovered Key:", recovered_key)

# Verify correctness
assert recovered_message == message, "Recovered message does not match the original!"
assert recovered_key == key, "Recovered key does not match the original!"





#c