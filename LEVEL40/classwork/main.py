def sum_array(numbers):
    total = 0          # 1. ვქმნით ცვლადს ჯამისთვის, საწყისი მნიშვნელობა 0
    for num in numbers:  # 2. ვავლით ყველა რიცხვს სიაში
        total += num     # 3. ვამატებთ თითოეულ რიცხვს ჯამში
    return total         # 4. ვაბრუნებთ საბოლოო ჯამს


def greet(name):
    #Good Luck (like you need it)
    return "Hello, " + name + " how are you doing today?"


def digitize(n):
    result = []
    if n == 0:          
        return [0]
    while n > 0:
        result.append(n % 10)  
        n = n // 10            
    return result


def make_upper_case(s):
    return s.upper()


def sum_of_squares(*numbers):
    return sum(x ** 2 for x in numbers)
def square_sum(numbers):
    total = 0                 
    for num in numbers:       
        total += num ** 2     
    return total