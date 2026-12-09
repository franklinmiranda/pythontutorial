text = "text"
print(text)

quotes = "This is a \"quote\""

print(quotes)

quote = 'This is a "quote"'
print(quote)

rawstring = r"This is a raw string \n\n"
print(rawstring)

multistring = """This is a 
multiline string"""
print(multistring)

new_quote = quotes + quote
print(new_quote)

new_new_quote = 3 * new_quote
print(new_new_quote)

new_new_quote = new_quote * 4
print(new_new_quote)

text = ('New text'
'new text')
print(text)

text = "Python"
print(text[0])
print(text[-1])

print(text[0:3])
print(text[:6])
print(text[1:])
print(text[1:6:2])

new_text = text[:3] + text[3:]
print(new_text)

print(len(text))

text = "python"
print(text.capitalize())

num = 19
print(f"The number is {num}")