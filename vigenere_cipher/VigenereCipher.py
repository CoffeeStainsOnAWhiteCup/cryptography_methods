from cipher import Cipher

class VigenereCipher(Cipher):
    
    def is_key_in_alphabet(self) -> bool:
        if set(self.key) <= set(self.alphabet):
            return True
        else:
            return False


    def encode(self):
        if self.is_key_in_alphabet():
            with open(self.path_to_file, 'r') as file:
                full_content = file.read()
                with open(self.path_to_encode, 'w') as encode_file:
                    encoded_content = []
                    counter = 0
                    for char in full_content:
                        if char in set(self.alphabet):
                           symbol_index = self.alphabet.index(char)
                           key_index = self.alphabet.index(self.key[counter%len(self.key)])
                           encode_symbol = self.alphabet[(symbol_index + key_index) % len(self.alphabet)]
                           encoded_content.append(encode_symbol)
                        else:
                            encoded_content.append(char)
                        counter +=1

                    encode_file.write("".join(encoded_content))


    def decode(self):
        if self.is_key_in_alphabet():
            with open(self.path_to_encode, 'r') as encode_file:
                encoded_content = encode_file.read()
                with open(self.path_to_decode, 'w') as decode_file:
                    decoded_content = []
                    counter = 0
                    for char in encoded_content:
                        if char in set(self.alphabet):
                            symbol_index = self.alphabet.index(char)
                            key_index = self.alphabet.index(self.key[counter%len(self.key)])
                            common_index = symbol_index - key_index
                            if common_index<0:
                                decode_symbol = self.alphabet[(common_index + len(self.alphabet))]
                            else:
                                decode_symbol = self.alphabet[common_index % len(self.alphabet)]
                            decoded_content.append(decode_symbol)
                        else:
                            decoded_content.append(char)
                        counter+=1
                    
                    decode_file.write("".join(decoded_content))

if __name__ == '__main__':
    vig_ciph = VigenereCipher('strung','p','p','p','abcdefghiklmnopqrstr')
    print(vig_ciph.is_key_in_alphabet()) 
