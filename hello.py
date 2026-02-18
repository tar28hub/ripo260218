"""簡単なPythonプログラム"""


def greet(name):
    """挨拶メッセージを返す"""
    return f"こんにちは、{name}さん！"


def add(a, b):
    """2つの数値を足す"""
    return a + b


def fizzbuzz(n):
    """1からnまでのFizzBuzzを返す"""
    results = []
    for i in range(1, n + 1):
        if i % 15 == 0:
            results.append("FizzBuzz")
        elif i % 3 == 0:
            results.append("Fizz")
        elif i % 5 == 0:
            results.append("Buzz")
        else:
            results.append(str(i))
    return results


if __name__ == "__main__":
    print(greet("世界"))
    print(f"3 + 5 = {add(3, 5)}")
    print("FizzBuzz (1-20):")
    for item in fizzbuzz(20):
        print(f"  {item}")
