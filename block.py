import hashlib
from datetime import datetime

class Block:
    def __init__(self, info, prev_hash=None, nums_of_zeros=0):
        self.info = info
        self.time_stamp = datetime.now()
        self.prev_hash = prev_hash
        self.nonce = 0
        self.nums_of_zeros = nums_of_zeros
        self.hash = self.calculate_hash()
        self.mine_block()


    def __str__(self):
        return f"Block Info: {self.info}, Time: {self.time_stamp}, Previous Hash: {self.prev_hash}, Nonce: {self.nonce}, Zeros: {self.nums_of_zeros}, Hash: {self.hash}"
    
    def __repr__(self):
        return self.__str__()

    def calculate_hash(self):
        return hashlib.sha256(f"{self.info}{self.time_stamp}{self.prev_hash}{self.nonce}".encode()).digest()
    
    def is_valid_hash(self, hash):

        limit = self.nums_of_zeros // 8
        reps = 0

        while reps < limit and hash[reps] == 0:
            reps += 1
        
        if reps < limit:
            return False
        
        
        leftover_bits = self.nums_of_zeros % 8
        
        if leftover_bits > 0:
            mask = 0xff << (8 - leftover_bits) & 0xff
            if hash[reps] & mask != 0:
                return False
        
        return True

    
    def mine_block(self):
        
        while self.is_valid_hash(self.calculate_hash()) is False:
            self.nonce += 1  
            
        self.hash = self.calculate_hash()