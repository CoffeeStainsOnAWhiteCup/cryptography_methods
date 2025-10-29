from pathlib import Path
from config import PreparingCriptographyMethod 

class Cipher:

    settings = PreparingCriptographyMethod()

    def __init__(
            self, 
            key,
            alphabet,
            path_to_file: Path = settings.incoming_file,
            path_to_encode : Path = settings.encoding_file, 
            path_to_decode: Path = settings.decoding_file,
            
            ):
        self.key = key
        self.path_to_file = path_to_file
        self.path_to_encode = path_to_encode
        self.path_to_decode = path_to_decode
        self.alphabet = alphabet

    def encode(self):
        pass
    
    def decode(self):
        pass

