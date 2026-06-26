texto1 = set(input("Texto 1: ").lower().split())
texto2 = set(input("\nTexto 2: ").lower().split())

print(f"Palavras em comum: {texto1 & texto2}")