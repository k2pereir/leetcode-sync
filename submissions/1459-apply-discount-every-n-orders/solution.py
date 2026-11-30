class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.products = products
        self.prices = prices
        self.prices_dict = {}
        self.customer = 1

        for product, price in zip(self.products, self.prices):
            self.prices_dict[product] = price
    
    def getBill(self, product: list[int], amount: list[int]) -> float:
        total = 0
        for p, a in zip(product, amount):
            total += self.prices_dict[p] * a
        if self.customer % self.n == 0:
            total = total * ((100 - self.discount) / 100)
        self.customer += 1
        return total
        
        


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)
