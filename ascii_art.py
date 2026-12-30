from PIL import Image, ImageDraw, ImageFont
import os

ASCII_CHARS = "@%#*+=-:. "

FIXED_WIDTH = 200


def get_image_files(folder):
    supported = (".jpg", ".jpeg", ".png", ".webp")
    files = []
    for f in os.listdir(folder):
        if f.lower().endswith(supported):
            files.append(f)
    return sorted(files)


def image_to_ascii(image_path, level=1):
    image = Image.open(image_path).convert("L")
    width, height = image.size
    aspect_ratio = height / width

    out_width = FIXED_WIDTH
    out_height = int(out_width * aspect_ratio * 0.55)

    intermediate_width = max(1, out_width * (101 - level) // 100)
    intermediate_height = max(1, int(intermediate_width * aspect_ratio * 0.55))

    image = image.resize((intermediate_width, intermediate_height))
    pixels = image.getdata()

    ascii_lines = []
    for i in range(intermediate_height):
        line = ""
        for j in range(intermediate_width):
            pixel = pixels[i * intermediate_width + j]
            line += ASCII_CHARS[pixel * len(ASCII_CHARS) // 256]
        ascii_lines.append(line)

    final_lines = []
    for r in range(out_height):
        src_r = min(intermediate_height - 1, int(r * intermediate_height / out_height))
        src_line = ascii_lines[src_r]
        expanded_line = ""
        for c in range(out_width):
            src_c = min(intermediate_width - 1, int(c * intermediate_width / out_width))
            expanded_line += src_line[src_c]
        final_lines.append(expanded_line)

    return "\n".join(final_lines)


def ascii_to_image(ascii_str, output_path, format_name):
    lines = ascii_str.split("\n")
    if lines and lines[-1] == "":
        lines = lines[:-1]

    rows = len(lines)
    cols = max(len(line) for line in lines) if lines else 1

    char_width = 10
    char_height = 18

    img_width = cols * char_width
    img_height = rows * char_height

    image = Image.new("RGB", (img_width, img_height), "black")
    draw = ImageDraw.Draw(image)

    try:
        font = ImageFont.truetype("consola.ttf", 16)
    except Exception:
        try:
            font = ImageFont.truetype("cour.ttf", 16)
        except Exception:
            font = ImageFont.load_default()

    char_brightness = {}
    for i, ch in enumerate(ASCII_CHARS):
        brightness = int(255 * i / (len(ASCII_CHARS) - 1)) if len(ASCII_CHARS) > 1 else 255
        char_brightness[ch] = (brightness, brightness, brightness)

    for r, line in enumerate(lines):
        for c, ch in enumerate(line):
            x = c * char_width
            y = r * char_height
            color = char_brightness.get(ch, (0, 0, 0))
            draw.text((x, y), ch, fill=color, font=font)

    if format_name.upper() == "JPG":
        image.convert("RGB").save(output_path, "JPEG")
    else:
        image.save(output_path, format_name)


def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    photos_folder = os.path.join(base_dir, "photos")
    results_folder = os.path.join(base_dir, "results")

    os.makedirs(photos_folder, exist_ok=True)
    os.makedirs(results_folder, exist_ok=True)

    print("=== Konverter Foto ke ASCII Art Monochrome ===")

    try:
        while True:
            image_files = get_image_files(photos_folder)

            if not image_files:
                print("\nFolder photos/ kosong. Silakan masukkan foto terlebih dahulu.")
                break

            print("\nFoto yang tersedia:")
            for idx, f in enumerate(image_files, 1):
                print(f"{idx}. {f}")

            try:
                choice = int(input("\nPilih nomor foto: ")) - 1
                if choice < 0 or choice >= len(image_files):
                    print("Nomor pilihan tidak valid.")
                    continue
            except ValueError:
                print("Masukkan angka yang valid.")
                continue

            selected = image_files[choice]
            image_path = os.path.join(photos_folder, selected)

            try:
                level = int(input("Masukkan level kejelasan (1-100, semakin tinggi semakin tidak jelas): "))
                if level < 1 or level > 100:
                    print("Level harus antara 1 sampai 100.")
                    continue
            except ValueError:
                print("Masukkan angka yang valid untuk level.")
                continue

            try:
                ascii_str = image_to_ascii(image_path, level)
            except Exception as e:
                print(f"Gagal memproses foto: {e}")
                continue

            print("\nFormat output yang tersedia:")
            print("1. PNG")
            print("2. JPG")
            try:
                fmt_choice = int(input("Pilih nomor format: "))
                if fmt_choice == 1:
                    output_format = "PNG"
                    ext = ".png"
                elif fmt_choice == 2:
                    output_format = "JPG"
                    ext = ".jpg"
                else:
                    print("Format tidak valid.")
                    continue
            except ValueError:
                print("Masukkan angka yang valid.")
                continue

            try:
                filename = input("Masukkan nama file hasil (tanpa ekstensi): ").strip()
                if not filename:
                    filename = os.path.splitext(selected)[0] + "_ascii"
            except EOFError:
                filename = os.path.splitext(selected)[0] + "_ascii"

            output_filename = filename + ext
            output_path = os.path.join(results_folder, output_filename)

            try:
                ascii_to_image(ascii_str, output_path, output_format)
            except Exception as e:
                print(f"Gagal menyimpan gambar: {e}")
                continue

            print(f"\nKonversi berhasil!")
            print(f"Hasil disimpan di: {output_path}")

            while True:
                try:
                    again = input("\nApakah ingin generate foto lagi? (Y/N): ").strip().upper()
                    if again == "N":
                        print("\nTerima kasih telah menggunakan program ini.")
                        return
                    elif again == "Y":
                        break
                    else:
                        print("Opsi tidak valid, silahkan pilih ulang.")
                except EOFError:
                    print("\nTerima kasih telah menggunakan program ini.")
                    return
    except KeyboardInterrupt:
        print("\nDibatalkan paksa oleh pengguna.")


if __name__ == "__main__":
    main()
