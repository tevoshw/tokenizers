from tokenizers import Tokenizer

frase = 'Para entender como as traduções são sincronizadas e facilitam o aprendizado de um novo idioma:'

tokenizer_ready = Tokenizer.from_file("tokenizer_nanogpt/tokenizer.json")

output_encoded = tokenizer_ready.encode(frase)
output_decoded = tokenizer_ready.decode(output_encoded.ids)

print(f'Frase Inicial: {frase} ')
print(f'Frase Inicial em tokens: {output_encoded.ids}')
print(f'Frase Inicial decodificada: {output_decoded}')