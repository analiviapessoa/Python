#4. Peça ao usuário para inserir a temperatura em Fahrenheit. Na sequência, calcule e exiba na tela a temperatura em Celsius.
far = float(input('Digite a temperatura em Fahrenheit: '))

cel = (far - 32)/1.8

print(f'\nA temperatura {far}°F em graus Celsius vale {cel:.2f}°C.')