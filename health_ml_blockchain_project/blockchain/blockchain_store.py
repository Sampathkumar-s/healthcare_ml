from web3 import Web3
import json

# Connect to Ganache
web3 = Web3(Web3.HTTPProvider("http://127.0.0.1:7545"))
assert web3.isConnected()

account = web3.eth.accounts[0]

# Load ABI
with open("HealthData.json") as f:
    abi = json.load(f)["abi"]

contract_address = "PASTE_CONTRACT_ADDRESS_HERE"
contract = web3.eth.contract(address=contract_address, abi=abi)

# Store data
tx = contract.functions.storeData(
    "Monday", 72, 37, 98
).transact({"from": account})

web3.eth.wait_for_transaction_receipt(tx)
print("✅ Data stored on blockchain")
