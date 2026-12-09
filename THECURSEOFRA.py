def english_to_hieroglyphs(text:str) -> str:
   hieroglyph_map = {
      "sh": "𓈙",  
      "ch": "𓍿",  
      "kh": "𓐍",  
      "th": "𓍿",
      "ph": "𓆑",  
      "a": "𓄿",   
        "b": "𓃀",   
        "c": "𓎡",   
        "d": "𓂧",   
        "e": "𓇋",   
        "f": "𓆑",  
        "g": "𓎼",   
        "h": "𓉔",   
        "i": "𓇋",    
        "j": "𓆓",   
        "k": "𓎡",  
        "l": "𓃭",   
        "m": "𓅓",  
        "n": "𓈖",  
        "o": "𓍯",  
        "p": "𓊪",   
        "q": "𓈎",   
        "r": "𓂋",   
        "s": "𓋴",   
        "t": "𓏏",   
        "u": "𓅱",  
        "v": "𓆑",   
        "w": "𓅱",   
        "x": "𓎡𓋴", 
        "y": "𓇌",   
        "z": "𓊃",  
   }
   text=text.lower()
   result=[]
   i=0
   while i<len(text):
      if i+1<len(text) and text[i:i+2] in hieroglyph_map:
        result.append(hieroglyph_map[text[i:i+2]])
        i += 2
      elif text[i] in hieroglyph_map:
        result.append(hieroglyph_map[text[i]])
        i += 1
      else:
        result.append(text[i])
        i += 1

   return"".join(result)
def main():
    print("i dont know why youre here or what you want but sure")
    try:
        user_input=input("enter text that is the english language crafted by the pasty whites:")
        if not all(char.isalpha() or char.isspace() for char in user_input):
            raise ValueError("letters only anubis will be coming to touch you")
            
        translated=english_to_hieroglyphs(user_input)
        print("here is your text bozo CURSE OF RA")
        print(f"hieroglyphs: {translated}\n")
    except ValueError as e:
        print(f"Error:{e}")
            

if __name__ == "__main__":
            main()

   
