#soal_1
#sebuahString = "glegandaloblkasf"
#slicing dari index 15 ke 3, lompat -4
#hasil1 = sebuahString[15:2:-4]
#print("output:",hasil1)

# Soal 2
#a = []
#b = [3,4,5,6,7,8,9,10]
#c = [1,2,3,4,5,6,7,8]

# gabungkan list b dan c, lalu buang duplikat dengan casting ke set
#a = sorted(set(b + c))

#print("Output :", set(a))   # Output : {1, 2, 3, 4, 5, 6, 7, 8, 9, 10}

#soal_3
#dataAsprak = ["sebuah adit", "king kholis", "paduka wildan", "maharaja fahmi"]

# balik setiap string dengan slicing [::-1]
#output = [nama[::-1] for nama in dataAsprak]

#print("output :", output)


#def decode_ascii(text, clues):
    result = ""
    for ch, offset in zip(text, clues):
        result += chr(ord(ch) + offset)
    return result

# Contoh dari soal
##lues1 = [-8, -8, -5]

#word2 = "Adit"
#clues2 = [36, 8, 0, -19]

#hasil1 = decode_ascii(word1, clues1)
#hasil2 = decode_ascii(word2, clues2)

#print("Hasil pertama:", hasil1)  # Kam
#print("Hasil kedua:", hasil2)    # Elia
#print("Gabungan:", hasil1 + " " + hasil2)   # Kam Elia
#print("Tanpa spasi:", hasil1 + hasil2)      


