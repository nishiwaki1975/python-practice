"""
変数と型の練習
"""

#1．数値型(int.float)
age: int = 30
height: float = 1.72
print(f"age={age}, type={type(age).__name__}")
print(f"height={height}, type={type(height).__name__}")

#2. 文字列型(str)
name: str = "Yuuki"
greeting: str = f"こんにちは, {name}!"
print(greeting)
print(f"name の文字数: {len(name)}")

#3.真偽値と none
is_active: bool = True
nothing = None
print(f"is_active={is_active}, nothing={nothing}")

#4.型変換
num_str: str = "42"
num_int: int = int(num_str)
print(f"文字列 '{num_str}' → 整数 {num_int} (*2 = {num_int * 2})")

#5. 文字列の基本操作
text: str = "Python practice"
print(text.upper())
print(text.lower())
print(text.replace("Python", "Hello"))
print(text.split(" "))
print([ord(c) for c in text])
print([ord(c) for c in " "])