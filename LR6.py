def encode(text: str) -> str:
    result = []
    for char in text:
        binary = f"{ord(char):08b}"
        tripled = "".join(bit * 3 for bit in binary)
        result.append(tripled)
    return "".join(result)


def decode(bits: str) -> str:
    # 1. Виправлення помилок за мажоритарним принципом у кожній трійці
    corrected_bits = []
    for i in range(0, len(bits), 3):
        triple = bits[i : i + 3]
        corrected_bits.append("1" if triple.count("1") >= 2 else "0")

    bit_stream = "".join(corrected_bits)

    # 2. Розбиття на 8-бітні байти та перетворення в ASCII-символи
    chars = []
    for i in range(0, len(bit_stream), 8):
        byte = bit_stream[i : i + 8]
        chars.append(chr(int(byte, 2)))

    return "".join(chars)


