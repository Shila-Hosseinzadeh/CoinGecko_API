pip install pycoingecko
from pycoingecko import CoinGeckoAPI
# creating API object
coin = CoinGeckoAPI()

# get price of bitcoin
btc_price = coin .get_price(ids = ['bitcoin'] , vs_currencies ='usd')
print (btc_price)
