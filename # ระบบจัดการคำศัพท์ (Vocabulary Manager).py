# ระบบจัดการคำศัพท์ (Vocabulary Manager)
# โครงงาน: การจัดการคำศัพท์ด้วย Insertion Sort, Merge Sort และ Binary Search

vocab = []  # เก็บคำศัพท์เป็น list of dict {"word": ..., "def": ...}


# ─── Insertion Sort ───────────────────────────────────────────────
def insertion_sort(arr):
    a = [x.copy() for x in arr]
    steps = 0
    print("\n  [Insertion Sort]")
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j]["word"].lower() > key["word"].lower():
            print(f"  เลื่อน '{a[j]['word']}' ไปขวา")
            a[j + 1] = a[j]
            j -= 1
            steps += 1
        a[j + 1] = key
    print(f"  รวม {steps} การเปรียบเทียบ")
    return a


# ─── Merge Sort ───────────────────────────────────────────────────
def merge_sort(arr):
    steps = [0]

    def merge(left, right):
        result = []
        i = j = 0
        while i < len(left) and j < len(right):
            steps[0] += 1
            if left[i]["word"].lower() <= right[j]["word"].lower():
                result.append(left[i]); i += 1
            else:
                result.append(right[j]); j += 1
        result.extend(left[i:])
        result.extend(right[j:])
        return result

    def ms(a):
        if len(a) <= 1:
            return a
        mid = len(a) // 2
        return merge(ms(a[:mid]), ms(a[mid:]))

    print("\n  [Merge Sort]")
    result = ms([x.copy() for x in arr])
    print(f"  รวม {steps[0]} การเปรียบเทียบ")
    return result


# ─── Binary Search ────────────────────────────────────────────────
def binary_search(arr, target):
    lo, hi = 0, len(arr) - 1
    steps = 0
    while lo <= hi:
        mid = (lo + hi) // 2
        steps += 1
        mid_word = arr[mid]["word"].lower()
        print(f"  ขั้นที่ {steps}: ตรวจ '{arr[mid]['word']}' (ช่วง {lo}–{hi})")
        if target.lower() == mid_word:
            print(f"  พบคำ '{arr[mid]['word']}' ใน {steps} ขั้นตอน")
            return mid
        elif target.lower() < mid_word:
            hi = mid - 1
        else:
            lo = mid + 1
    print(f"  ไม่พบ '{target}' ใน {steps} ขั้นตอน")
    return -1


# ─── แสดงผล ───────────────────────────────────────────────────────
def display_vocab(lst, title="รายการคำศัพท์"):
    print(f"\n{'─'*50}")
    print(f"  {title} ({len(lst)} คำ)")
    print(f"{'─'*50}")
    if not lst:
        print("  (ยังไม่มีคำศัพท์)")
    for i, v in enumerate(lst, 1):
        print(f"  {i:>3}. {v['word']}")
        print(f"       {v['def']}")
    print(f"{'─'*50}")


# ─── เมนูหลัก ─────────────────────────────────────────────────────
def menu():
    sorted_vocab = []
    sort_algo = ""

    while True:
        print("\n╔══════════════════════════════╗")
        print("║     ระบบจัดการคำศัพท์       ║")
        print("╠══════════════════════════════╣")
        print("║  1. เพิ่มคำศัพท์             ║")
        print("║  2. แก้ไขคำศัพท์             ║")
        print("║  3. ลบคำศัพท์                ║")
        print("║  4. เรียงลำดับ (Insertion)   ║")
        print("║  5. เรียงลำดับ (Merge)       ║")
        print("║  6. แสดงคำศัพท์ทั้งหมด       ║")
        print("║  7. ค้นหาคำศัพท์             ║")
        print("║  0. ออกจากโปรแกรม            ║")
        print("╚══════════════════════════════╝")
        print(f"  คำศัพท์ในระบบ: {len(vocab)} คำ"
              + (f"  |  เรียงด้วย: {sort_algo}" if sort_algo else ""))

        choice = input("\nเลือกเมนู: ").strip()

        # 1. เพิ่มคำศัพท์
        if choice == "1":
            word = input("  คำศัพท์: ").strip()
            if not word:
                print("  [!] กรุณากรอกคำศัพท์")
                continue
            if any(v["word"].lower() == word.lower() for v in vocab):
                print(f"  [!] '{word}' มีอยู่ในระบบแล้ว")
                continue
            definition = input("  คำนิยาม: ").strip()
            if not definition:
                print("  [!] กรุณากรอกคำนิยาม")
                continue
            vocab.append({"word": word, "def": definition})
            sorted_vocab = []
            sort_algo = ""
            print(f"  [✓] เพิ่ม '{word}' สำเร็จ")

        # 2. แก้ไขคำศัพท์
        elif choice == "2":
            display_vocab(vocab, "คำศัพท์ปัจจุบัน (ยังไม่เรียง)")
            word = input("  พิมพ์คำที่ต้องการแก้ไข: ").strip()
            idx = next((i for i, v in enumerate(vocab) if v["word"].lower() == word.lower()), -1)
            if idx == -1:
                print(f"  [!] ไม่พบ '{word}'")
                continue
            print(f"  คำเดิม: {vocab[idx]['word']}")
            print(f"  นิยามเดิม: {vocab[idx]['def']}")
            new_word = input("  คำศัพท์ใหม่ (Enter = คงเดิม): ").strip()
            new_def  = input("  นิยามใหม่  (Enter = คงเดิม): ").strip()
            if new_word:
                vocab[idx]["word"] = new_word
            if new_def:
                vocab[idx]["def"] = new_def
            sorted_vocab = []
            sort_algo = ""
            print(f"  [✓] แก้ไขสำเร็จ")

        # 3. ลบคำศัพท์
        elif choice == "3":
            display_vocab(vocab, "คำศัพท์ปัจจุบัน (ยังไม่เรียง)")
            word = input("  พิมพ์คำที่ต้องการลบ: ").strip()
            before = len(vocab)
            vocab[:] = [v for v in vocab if v["word"].lower() != word.lower()]
            sorted_vocab = [v for v in sorted_vocab if v["word"].lower() != word.lower()]
            if len(vocab) < before:
                print(f"  [✓] ลบ '{word}' สำเร็จ")
            else:
                print(f"  [!] ไม่พบ '{word}'")

        # 4. Insertion Sort
        elif choice == "4":
            if not vocab:
                print("  [!] ยังไม่มีคำศัพท์")
                continue
            sorted_vocab = insertion_sort(vocab)
            sort_algo = "Insertion Sort"
            display_vocab(sorted_vocab, "ผลลัพธ์หลังเรียง (Insertion Sort)")

        # 5. Merge Sort
        elif choice == "5":
            if not vocab:
                print("  [!] ยังไม่มีคำศัพท์")
                continue
            sorted_vocab = merge_sort(vocab)
            sort_algo = "Merge Sort"
            display_vocab(sorted_vocab, "ผลลัพธ์หลังเรียง (Merge Sort)")

        # 6. แสดงคำศัพท์ทั้งหมด
        elif choice == "6":
            if sorted_vocab:
                display_vocab(sorted_vocab, f"คำศัพท์ทั้งหมด (เรียงด้วย {sort_algo})")
            else:
                display_vocab(vocab, "คำศัพท์ทั้งหมด (ยังไม่ได้เรียง)")

        # 7. ค้นหา
        elif choice == "7":
            if not vocab:
                print("  [!] ยังไม่มีคำศัพท์")
                continue
            target = input("  คำที่ต้องการค้นหา: ").strip()
            # ถ้ายังไม่ได้เรียงให้เรียงก่อนด้วย Merge Sort
            if not sorted_vocab:
                print("  (ยังไม่ได้เรียง → เรียงด้วย Merge Sort อัตโนมัติ)")
                sorted_vocab = merge_sort(vocab)
                sort_algo = "Merge Sort"
            print(f"\n  [Binary Search] ค้นหา '{target}'")
            idx = binary_search(sorted_vocab, target)
            if idx != -1:
                v = sorted_vocab[idx]
                print(f"\n  ═══ พบคำศัพท์ ═══")
                print(f"  คำ    : {v['word']}")
                print(f"  นิยาม : {v['def']}")

        # 0. ออก
        elif choice == "0":
            print("\n  ขอบคุณที่ใช้งานโปรแกรม 👋\n")
            break

        else:
            print("  [!] กรุณาเลือกเมนู 0–7")


if __name__ == "__main__":
    menu()