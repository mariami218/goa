#1 
def interest(p, r, n):
    simple = p * (1 + r * n)
    compound = p * ((1 + r) ** n)
    return [round(simple), round(compound)]

#2
def to_currency(price):
    number_str = str(price)
    result = ""
    count = 0
    
    for digit in reversed(number_str):
        result = digit + result
        count += 1
        if count % 3 == 0 and count != len(number_str):
            result = "," + result
    
    return result

#3
def summation(num):
    return sum(range(1, num + 1))
#4
def capitals_first(text):
    words = text.split()
    words = [w for w in words if w[0].isalpha()]   
    
    upper_words = list(filter(lambda w: w[0].isupper(), words))
    lower_words = list(filter(lambda w: w[0].islower(), words))
    
    return " ".join(upper_words + lower_words)