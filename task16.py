import numpy as np

def create_test_bmp(filename='input.bmp', width=100, height=100):
    """Создает простой тестовый BMP файл (24-битный)"""
    filesize = 54 + width * height * 3  
    bmp_header = bytearray()
    
    
    bmp_header.extend(b'BM')           
    bmp_header.extend(filesize.to_bytes(4, 'little'))  
    bmp_header.extend(b'\x00\x00')     # Reserved
    bmp_header.extend(b'\x00\x00')     # Reserved
    bmp_header.extend((54).to_bytes(4, 'little'))  
    
    # DIB заголовок (40 байт)
    bmp_header.extend((40).to_bytes(4, 'little'))   
    bmp_header.extend(width.to_bytes(4, 'little'))  
    bmp_header.extend(height.to_bytes(4, 'little'))
    bmp_header.extend((1).to_bytes(2, 'little'))    
    bmp_header.extend((24).to_bytes(2, 'little'))   
    bmp_header.extend(b'\x00\x00\x00\x00')          
    bmp_header.extend((width * height * 3).to_bytes(4, 'little'))  
    bmp_header.extend((2835).to_bytes(4, 'little')) 
    bmp_header.extend((2835).to_bytes(4, 'little')) 
    bmp_header.extend(b'\x00\x00\x00\x00')          
    bmp_header.extend(b'\x00\x00\x00\x00')          
    
    
    pixel_data = bytearray()
    for y in range(height):
        for x in range(width):
            val = int((x + y) * 255 / (width + height))  
            pixel_data.extend([val, val, val])  
        
        padding = (4 - (width * 3) % 4) % 4
        pixel_data.extend(b'\x00' * padding)
    
    with open(filename, 'wb') as f:
        f.write(bmp_header + pixel_data)
    print(f"Создан тестовый файл {filename}")

def bmp_negative(input_file='input.bmp', output_file='negative.bmp'):
    try:
        with open(input_file, 'rb') as f:
            header = f.read(54)
            data = f.read()
        
        
        if header[:2] != b'BM':
            print("Ошибка: файл не является BMP")
            return
        
        
        negative_data = bytes([255 - b for b in data])
        
        with open(output_file, 'wb') as f:
            f.write(header + negative_data)
        
        print(f"Негатив создан! Сохранен в {output_file}")
        
    except FileNotFoundError:
        print(f"Файл {input_file} не найден. Создаю тестовый файл...")
        create_test_bmp(input_file)
        # Повторяем попытку
        bmp_negative(input_file, output_file)


bmp_negative()