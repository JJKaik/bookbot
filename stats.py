def text_word_counter(text):
    text_as_list = text.split()
    return len(text_as_list)

#def character_counter(text):           #tekee tekstistä dict, jossa on aakkoset ja niiden lukumäärä tekstissä
 #   alphabet = "abcdefghijklmnopqrstyvwxyzæâêëô"
  #  lower_case_text = str.lower(text)
   # characters = {}
    #for char in alphabet:           # tämä on huono ja hidas. Käy tekstin läpi len(alphabet) kertaa kun paremmalla koodilla 1 kerta riittää
     #   characters[char]= 0
      #  for letter in lower_case_text:
       #     if char == letter:
        #        characters[char] = characters[char] + 1
   # return characters

def character_counter(text):            #tämä huomattavasti parempi kuin yllä koska käy tekstin läpi vain kerran
    lower_case_text = str.lower(text)
    characters = {}
    for letter in lower_case_text:
        if letter in characters:
            characters[letter] += 1
        else:
            characters[letter] = 1
    return characters

def sort_on(items):                     # palauttaa dict entryn "num" arvon
    return items["num"]

def sorted_list(character_dict):        # tekee isosta dict listan pienempiä ja tulostaa ulos esiintymismäärän mukaan
    new_dict = {}
    new_list = []
    for char, count in character_dict.items():     
        new_dict = {"char" : char, "num" : count}
        new_list.append(new_dict)
    new_list.sort(reverse=True, key=sort_on)


    for i in range(0,len(new_list)):
        if new_list[i]["char"] in "abcdefghijklmnopqrstuvwxyz":
            print(f"{new_list[i]["char"]}: {new_list[i]["num"]}")
