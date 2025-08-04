from block import Block
from random_generator import generate_transaction
from datetime import datetime

class BlockChain:
    def __init__(self):
        self.chain = []
        self.dificulty = 0
        self.add_block()

    def add_block(self):
        start_time = datetime.now()
        new_block = Block(
            generate_transaction(),
            self.chain[-1].hash if self.chain else None,
            nums_of_zeros=self.dificulty
        )
        self.chain.append(new_block)
        end_time = datetime.now()
        duration = (end_time - start_time).total_seconds()
        if duration > 15:
            self.dificulty -= 1
        else:
            self.dificulty += 1
        return duration

    def verify_chain(self):
        for i in range(1, len(self.chain)):
            block = self.chain[i]
            prev_block = self.chain[i-1]
            if (
                block.calculate_hash() != block.hash or
                not block.is_valid_hash(block.hash) or
                block.prev_hash != prev_block.hash
            ):
                return False
        return True

    def read_block(self, i):
        if i < 0 or i >= len(self.chain):
            return None
        return self.chain[i]

    def modify_block(self, i, new_info):
        if i < 0 or i >= len(self.chain):
            return False
        target_block = self.chain[i]
        target_block.info = new_info
        target_block.mine_block()
        return True

    def delete_block(self, i):
        if i < 0 or i >= len(self.chain):
            return False
        self.chain = self.chain[:i]
        return True

    def __str__(self):
        return "\n".join(str(block) for block in self.chain)