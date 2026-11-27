import os
from web3 import Web3

# --- Configuration ---
# Replace with your actual RPC URL (e.g., Infura, Alchemy).
# You can get a free one from Infura or Alchemy. Example:
# "https://mainnet.infura.io/v3/YOUR_INFURA_PROJECT_ID"
# A public RPC is used by default for easier demonstration, but may have rate limits.
RPC_URL = os.getenv("WEB3_RPC_URL", "https://rpc.ankr.com/eth")

# An example ERC-20 token address (e.g., USDC on Ethereum Mainnet)
TOKEN_ADDRESS = "0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48" # USDC

# An example wallet address that might have approvals
# This is a random address from Etherscan with some USDC and approvals
OWNER_ADDRESS = "0x5a16552f59f936e474404095de370678e7624023"

# An example spender address (e.g., Uniswap V2 Router)
SPENDER_ADDRESS = "0x7a250d5630B4cF539739dF2C5dAcb4c659F2488D" # Uniswap V2 Router

# Minimal ERC-20 ABI for allowance and decimals functions
ERC20_ABI = [
    {
        "constant": True,
        "inputs": [{"name": "_owner", "type": "address"}, {"name": "_spender", "type": "address"}],
        "name": "allowance",
        "outputs": [{"name": "", "type": "uint256"}],
        "payable": False,
        "stateMutability": "view",
        "type": "function",
    },
    {
        "constant": True,
        "inputs": [],
        "name": "decimals",
        "outputs": [{"name": "", "type": "uint8"}],
        "payable": False,
        "stateMutability": "view",
        "type": "function",
    }
]

def get_token_allowance(web3_instance, token_address, owner_address, spender_address):
    """
    Checks the token allowance for a specific owner and spender.
    """
    token_contract = web3_instance.eth.contract(address=web3_instance.to_checksum_address(token_address), abi=ERC20_ABI)

    try:
        # --- Core concept: Querying the allowance ---
        # This function call retrieves how many tokens (in wei) the spender
        # is permitted to withdraw from the owner's address.
        allowance_wei = token_contract.functions.allowance(
            web3_instance.to_checksum_address(owner_address),
            web3_instance.to_checksum_address(spender_address)
        ).call()

        decimals = token_contract.functions.decimals().call()
        allowance_human = allowance_wei / (10 ** decimals)

        print(f"\n--- Token Approval Audit ---")
        print(f"Token Address: {token_address}")
        print(f"Owner Address: {owner_address}")
        print(f"Spender Address: {spender_address}")
        print(f"Raw Allowance (wei): {allowance_wei}")
        print(f"Decimals: {decimals}")
        print(f"Allowance (human-readable): {allowance_human}")

        if allowance_human > 0:
            print(f"Status: {spender_address} has an active approval to spend {allowance_human} tokens from {owner_address}.")
            print("Action: Consider revoking or reducing this approval if it's no longer needed to enhance security.")
        else:
            print(f"Status: {spender_address} has no active approval to spend tokens from {owner_address}.")

        return allowance_human

    except Exception as e:
        print(f"Error checking allowance: {e}")
        return None

if __name__ == "__main__":
    print("Connecting to Ethereum node...")
    w3 = Web3(Web3.HTTPProvider(RPC_URL))

    if not w3.is_connected():
        print(f"Failed to connect to Ethereum node at {RPC_URL}. Please check your RPC_URL.")
    else:
        print(f"Successfully connected to Ethereum node at {RPC_URL}")
        print(f"Current block number: {w3.eth.block_number}")

        # Demonstrate checking allowance for the configured addresses
        get_token_allowance(w3, TOKEN_ADDRESS, OWNER_ADDRESS, SPENDER_ADDRESS)
