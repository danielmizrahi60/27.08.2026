def apply_discount(price,precent =10):
    '''
    printing the price after applying discount
    :param price:none
    :param precent:10
    :return: price after applying discount
    '''
    after_discount = price*precent / 100
    return price - after_discount
print(apply_discount(200))
print(apply_discount(200, 25))
print(apply_discount(200, precent= 50))
print(apply_discount(price=80, precent= 5))
