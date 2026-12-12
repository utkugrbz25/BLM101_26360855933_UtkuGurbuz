# BLM101 Bilgisayar Mühendisliğine Giriş - Dönem Projesi
# Proje 4: Makine Döngüsü ve Akümülatör CPU Simülatörü
# --- İŞLEMCİ YAZMAÇLARI (REGISTERS) ---
pc = 0      # Program Sayacı (Program Counter)
ir = ""     # Komut Yazmacı (Instruction Register)
acc = 0     # Akümülatör (Accumulator)
# --- 1. KOMUTU GETİR (FETCH) ---
# Bu fonksiyon PC'nin gösterdiği komutu bellekten alır ve IR'ye yazar.
def fetch(hafiza, adres):
    return hafiza[adres]
# --- 2. KOMUTU ÇÖZ (DECODE) ---
# Bu fonksiyon gelen komut metnini işlem (opcode) ve sayı (operand) olarak ayırır.
def decode(komut):
    parcalar = komut.split()
    opcode = parcalar[0].upper()
    operand = int(parcalar[1]) if len(parcalar) > 1 else None
    return opcode, operand
# --- 3. KOMUTU YÜRÜT (EXECUTE) ---
# Bu fonksiyon çözülen komuta göre Akümülatör üzerinde matematiksel işlem yapar.
def execute(opcode, operand):
    global acc
    if opcode == "LOAD":
        acc = operand
    elif opcode == "ADD":
        acc += operand
    elif opcode == "SUB":
        acc -= operand
    elif opcode == "MUL":
        acc *= operand
# --- ANA PROGRAM VE MAKİNE DÖNGÜSÜ ---
def main():
    global pc, ir, acc
    
    print("=== MİNİ CPU AKÜMÜLATÖR SİMÜLATÖRÜ ===")
    
    # Kullanıcıdan komutları alma (Hafıza / RAM)
    hafiza = []
    print("Komutları sırayla girin (Bitirmek için HALT yazın):")
    print("Örnek: LOAD 10 -> ADD 5 -> SUB 3 -> MUL 2 -> HALT\n")
    
    while True:
        komut = input(f"Adres [{len(hafiza)}]> ").strip()
        if komut != "":
            hafiza.append(komut)
            if komut.upper() == "HALT":
                break
    print("\n--- İŞLEMCİ ÇALIŞMA DÖNGÜSÜ BAŞLADI ---")
    # Makine Döngüsü (Fetch -> Decode -> Execute)
    while pc < len(hafiza):
        # 1. FETCH
        ir = fetch(hafiza, pc)
        
        # 2. DECODE
        opcode, operand = decode(ir)
        
        # Sayaç bir sonraki adrese ilerletilir
        pc += 1
        
        # Eğer durdurma komutu geldiyse döngüden çık
        if opcode == "HALT":
            print(f"FETCH: {ir} | DECODE: {opcode} | HALT algılandı, durduruluyor.")
            break
            
        # 3. EXECUTE
        execute(opcode, operand)
        
        # Yönerge şartı: Her adımda PC ve Akümülatör raporlanır
        print(f"FETCH: {ir:<10} | PC: {pc} | Akümülatör: {acc}")
    print("---------------------------------------")
    print(f"İŞLEM BİTTİ | Nihai Akümülatör Değeri: {acc}")
# Programı başlat
main()