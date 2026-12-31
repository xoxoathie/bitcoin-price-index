# Bitcoin Price Index

CS50P project fetching the live Bitcoin price from the CoinCap API and printing the USD value of a given amount of Bitcoin.

This program was written for Harvard's CS50 Programming with Python (CS50P). It takes a number of Bitcoin as a command-line argument, requests the current Bitcoin price in USD from the CoinCap API using the `requests` library, and prints the total value formatted to four decimal places. It validates the command-line argument and exits with an error message if the argument is missing, is not a number, or the API request fails.

## Usage

First, insert your own CoinCap API key in `bitcoin.py`, replacing `"YOUR_API_KEY"`:

```python
api_key = "YOUR_API_KEY"
```

Then run:

```bash
python bitcoin.py <amount>
```

For example, `python bitcoin.py 2` prints the current USD value of 2 Bitcoin.
