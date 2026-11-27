# Check ERC20 Token Approvals

This example Python script demonstrates how to audit token approvals on the Ethereum blockchain. It connects to an RPC endpoint, queries an ERC-20 token contract, and checks the `allowance` granted by a specific owner address to a spender address. This helps identify active approvals that might pose security risks if no longer needed.

## Language

`python`

## How to Run

1. Install `web3.py`: `pip install web3`
2. Run the script: `python main.py`
3. (Optional) Set `WEB3_RPC_URL` environment variable for a custom RPC endpoint.

## Original Article

This example accompanies the Turkish article: [Şirket Cüzdanlarında Token Onaylarını Denetleme: Kapsamlı Bir Kılavuz](https://fatihsoysal.com/blog/sirket-cuzdanlarinda-token-onaylarini-denetleme-kapsamli-bir-kilavuz/).

## License

MIT — see [LICENSE](LICENSE).
