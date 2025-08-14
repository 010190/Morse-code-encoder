CODE = {'A': '.-',     'B': '-...',   'C': '-.-.',
        'D': '-..',    'E': '.',      'F': '..-.',
        'G': '--.',    'H': '....',   'I': '..',
        'J': '.---',   'K': '-.-',    'L': '.-..',
        'M': '--',     'N': '-.',     'O': '---',
        'P': '.--.',   'Q': '--.-',   'R': '.-.',
        'S': '...',    'T': '-',      'U': '..-',
        'V': '...-',   'W': '.--',    'X': '-..-',
        'Y': '-.--',   'Z': '--..',

        '0': '-----',  '1': '.----',  '2': '..---',
        '3': '...--',  '4': '....-',  '5': '.....',
        '6': '-....',  '7': '--...',  '8': '---..',
        '9': '----.'
        }

INV_CODE  = {value:key for key,value in CODE.items()}


def encode(word):
    encoded_list = [CODE[char.upper()] for char in word if char.upper() in CODE]
    morse_word = "".join(encoded_list)
    print(morse_word)
    return encoded_list

def decode(word):
    decoded_word = ""
    decode_list = [char for char in word]
    for char in decode_list:
        if char in INV_CODE:
            decoded_word += INV_CODE[char]
    print(decoded_word)

if __name__ == '__main__':
    word = input("Type your word:")
    encoded = encode(word)
    decode(encoded)
