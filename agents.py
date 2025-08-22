from utils import transfer_funds
from context import BASE_CONTEXT

class BankAgent:
    def __init__(self):
        self.context = BASE_CONTEXT

    def transfer(self, from_acc, to_acc, amount):
        success, result = transfer_funds(from_acc, to_acc, amount)
        return success, result
