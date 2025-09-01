def fizzbuzz(n):
    """Retorna Fizz se n é múltiplo de 3, Buzz se múltiplo de 5,
    FizzBuzz se múltiplo de 15, ou o número em string caso contrário."""
    if n % 15 == 0:
        return "FizzBuzz"
    elif n % 3 == 0:
        return "Fizz"
    elif n % 5 == 0:
        return "Buzz"
    else:
        return str(n)

