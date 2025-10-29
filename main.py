from vigenere_cipher.VigenereCipher import VigenereCipher

vig_cip = VigenereCipher(
        key='string', 
        alphabet = 'abcdefghijklmnopqrstuvwxyz '
        )
vig_cip.encode()
vig_cip.decode()
