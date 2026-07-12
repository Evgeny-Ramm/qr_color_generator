#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# qr_color_generator.py
# Генератор QR-кодов с настраиваемыми цветами.

import argparse
import qrcode

def main():
    parser = argparse.ArgumentParser(description="генератор QR-кодов с цветом")
    parser.add_argument("data", help="текст или ссылка для кодирования")
    parser.add_argument("-o", "--output", default="qrcode.png", help="имя выходного файла")
    parser.add_argument("--fg", default="black", help="цвет переднего плана (по умолчанию black)")
    parser.add_argument("--bg", default="white", help="цвет фона (по умолчанию white)")
    args = parser.parse_args()

    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    qr.add_data(args.data)
    qr.make(fit=True)

    img = qr.make_image(fill_color=args.fg, back_color=args.bg)
    img.save(args.output)
    print(f"QR-код сохранён в {args.output}")

if __name__ == "__main__":
    main()
