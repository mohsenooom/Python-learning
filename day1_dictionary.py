coins ={
	'BTC' : 0.4,
	'ETH' : 2,
	'SOL' :13.54
}

del coins['ETH']

x = coins.pop('SOL')
print(x)

print(coins)


print('-----')

fruits = {
    'apple': 5,
    'banana': 2,
    'orange': 8,
    'grape': 1
}

del fruits['grape']
sold_banana = fruits.pop('banana')
print(f'Sold {sold_banana} bananas')
fruits['melon'] = 3


for fruit,amount in fruits.items():
    print('In stock:', fruit)
    
print(fruits)
