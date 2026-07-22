#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 鼠术 - 拼豆图纸生成器
# Version: 1.0.0

from PIL import Image, ImageDraw, ImageFont
import numpy as np
import argparse
import os


PERLER_COLORS = {
    # Series A
    'A1': (250, 244, 200),
    'A10': (247, 124, 49),
    'A11': (255, 221, 153),
    'A12': (254, 159, 114),
    'A13': (255, 195, 101),
    'A14': (253, 84, 61),
    'A15': (255, 243, 101),
    'A16': (255, 255, 159),
    'A17': (255, 227, 110),
    'A18': (254, 190, 125),
    'A19': (253, 124, 114),
    'A2': (255, 255, 213),
    'A20': (255, 213, 104),
    'A21': (255, 227, 149),
    'A22': (244, 245, 125),
    'A23': (230, 201, 183),
    'A24': (247, 248, 162),
    'A25': (255, 214, 125),
    'A26': (255, 200, 48),
    'A3': (254, 255, 139),
    'A4': (251, 237, 86),
    'A5': (244, 215, 56),
    'A6': (254, 172, 76),
    'A7': (254, 139, 76),
    'A8': (255, 218, 69),
    'A9': (255, 153, 91),

    # Series B
    'B1': (230, 238, 49),
    'B10': (149, 211, 194),
    'B11': (93, 114, 42),
    'B12': (22, 111, 65),
    'B13': (202, 235, 123),
    'B14': (173, 233, 70),
    'B15': (46, 81, 50),
    'B16': (197, 237, 156),
    'B17': (155, 177, 58),
    'B18': (230, 238, 73),
    'B19': (36, 184, 140),
    'B2': (99, 243, 71),
    'B20': (194, 240, 204),
    'B21': (21, 106, 107),
    'B22': (11, 60, 67),
    'B23': (48, 58, 33),
    'B24': (238, 252, 165),
    'B25': (78, 132, 109),
    'B26': (141, 122, 53),
    'B27': (204, 225, 175),
    'B28': (158, 229, 185),
    'B29': (197, 226, 84),
    'B3': (158, 247, 128),
    'B30': (226, 252, 177),
    'B31': (176, 231, 146),
    'B32': (156, 171, 90),
    'B4': (93, 224, 53),
    'B5': (53, 227, 82),
    'B6': (101, 226, 166),
    'B7': (61, 175, 128),
    'B8': (28, 156, 79),
    'B9': (39, 82, 58),

    # Series C
    'C1': (232, 255, 231),
    'C10': (62, 188, 226),
    'C11': (40, 221, 222),
    'C12': (28, 51, 77),
    'C13': (205, 232, 255),
    'C14': (213, 253, 255),
    'C15': (34, 196, 198),
    'C16': (21, 87, 168),
    'C17': (4, 209, 246),
    'C18': (29, 51, 68),
    'C19': (24, 135, 162),
    'C2': (169, 249, 252),
    'C20': (23, 109, 175),
    'C21': (190, 221, 255),
    'C22': (103, 180, 190),
    'C23': (200, 226, 255),
    'C24': (124, 196, 255),
    'C25': (169, 229, 229),
    'C26': (60, 174, 216),
    'C27': (211, 223, 250),
    'C28': (187, 207, 237),
    'C29': (52, 72, 142),
    'C3': (160, 226, 251),
    'C4': (65, 204, 255),
    'C5': (1, 172, 235),
    'C6': (80, 170, 240),
    'C7': (54, 119, 210),
    'C8': (15, 84, 192),
    'C9': (50, 75, 202),

    # Series D
    'D1': (174, 180, 242),
    'D10': (54, 24, 81),
    'D11': (185, 186, 225),
    'D12': (222, 154, 212),
    'D13': (185, 0, 149),
    'D14': (139, 39, 155),
    'D15': (47, 31, 144),
    'D16': (227, 225, 238),
    'D17': (196, 212, 246),
    'D18': (164, 94, 199),
    'D19': (216, 195, 215),
    'D2': (133, 142, 221),
    'D20': (156, 50, 178),
    'D21': (154, 0, 155),
    'D22': (51, 58, 149),
    'D23': (235, 218, 252),
    'D24': (119, 134, 229),
    'D25': (73, 79, 199),
    'D26': (223, 194, 248),
    'D3': (47, 84, 175),
    'D4': (24, 42, 132),
    'D5': (184, 67, 197),
    'D6': (172, 123, 222),
    'D7': (136, 84, 179),
    'D8': (226, 211, 255),
    'D9': (213, 185, 248),

    # Series E
    'E1': (253, 211, 204),
    'E10': (211, 55, 147),
    'E11': (252, 221, 210),
    'E12': (247, 143, 195),
    'E13': (181, 0, 109),
    'E14': (255, 209, 186),
    'E15': (248, 199, 201),
    'E16': (255, 243, 235),
    'E17': (255, 226, 234),
    'E18': (255, 199, 219),
    'E19': (254, 186, 213),
    'E2': (254, 192, 223),
    'E20': (216, 199, 209),
    'E21': (189, 157, 161),
    'E22': (183, 133, 161),
    'E23': (147, 122, 141),
    'E24': (225, 188, 232),
    'E3': (255, 183, 231),
    'E4': (232, 100, 158),
    'E5': (245, 81, 162),
    'E6': (241, 61, 116),
    'E7': (198, 52, 120),
    'E8': (255, 219, 233),
    'E9': (233, 112, 204),

    # Series F
    'F1': (253, 149, 123),
    'F10': (138, 69, 38),
    'F11': (90, 33, 33),
    'F12': (253, 78, 106),
    'F13': (243, 87, 68),
    'F14': (255, 169, 173),
    'F15': (211, 0, 34),
    'F16': (254, 194, 166),
    'F17': (230, 156, 121),
    'F18': (211, 124, 70),
    'F19': (193, 68, 74),
    'F2': (252, 61, 70),
    'F20': (205, 147, 145),
    'F21': (247, 180, 198),
    'F22': (253, 192, 208),
    'F23': (246, 126, 102),
    'F24': (230, 152, 170),
    'F25': (229, 75, 79),
    'F3': (247, 73, 65),
    'F4': (252, 40, 60),
    'F5': (231, 0, 47),
    'F6': (148, 54, 48),
    'F7': (151, 25, 55),
    'F8': (188, 0, 40),
    'F9': (226, 103, 122),

    # Series G
    'G1': (255, 226, 206),
    'G10': (217, 140, 57),
    'G11': (224, 197, 147),
    'G12': (255, 200, 144),
    'G13': (183, 113, 74),
    'G14': (141, 97, 76),
    'G15': (252, 249, 224),
    'G16': (242, 217, 186),
    'G17': (120, 82, 75),
    'G18': (255, 228, 204),
    'G19': (224, 121, 53),
    'G2': (255, 196, 170),
    'G20': (169, 64, 35),
    'G21': (184, 133, 88),
    'G3': (244, 195, 165),
    'G4': (225, 179, 131),
    'G5': (237, 176, 69),
    'G6': (233, 156, 23),
    'G7': (157, 91, 62),
    'G8': (117, 56, 50),
    'G9': (230, 180, 131),

    # Series H
    'H1': (253, 251, 255),
    'H10': (238, 233, 234),
    'H11': (206, 205, 213),
    'H12': (255, 245, 237),
    'H13': (245, 236, 210),
    'H14': (207, 215, 211),
    'H15': (152, 166, 168),
    'H16': (29, 20, 20),
    'H17': (241, 237, 237),
    'H18': (255, 253, 240),
    'H19': (246, 239, 226),
    'H2': (254, 255, 255),
    'H20': (148, 159, 163),
    'H21': (255, 251, 225),
    'H22': (202, 202, 212),
    'H23': (154, 157, 148),
    'H3': (182, 177, 186),
    'H4': (137, 133, 140),
    'H5': (72, 70, 78),
    'H6': (47, 43, 47),
    'H7': (0, 0, 0),
    'H8': (231, 214, 219),
    'H9': (237, 237, 237),

    # Series M
    'M1': (188, 198, 184),
    'M10': (197, 178, 188),
    'M11': (159, 117, 148),
    'M12': (100, 71, 73),
    'M13': (209, 144, 102),
    'M14': (199, 115, 98),
    'M15': (117, 125, 120),
    'M2': (138, 163, 134),
    'M3': (105, 125, 128),
    'M4': (227, 210, 188),
    'M5': (208, 204, 170),
    'M6': (176, 167, 130),
    'M7': (180, 164, 151),
    'M8': (179, 130, 129),
    'M9': (165, 135, 103),

}


def rgb_to_lab(rgb):
    """Convert RGB to CIELAB color space"""
    r, g, b = rgb[0] / 255.0, rgb[1] / 255.0, rgb[2] / 255.0
    
    # sRGB to XYZ
    r = ((r + 0.055) / 1.055) ** 2.4 if r > 0.04045 else r / 12.92
    g = ((g + 0.055) / 1.055) ** 2.4 if g > 0.04045 else g / 12.92
    b = ((b + 0.055) / 1.055) ** 2.4 if b > 0.04045 else b / 12.92
    
    x = (r * 0.4124 + g * 0.3576 + b * 0.1805) / 0.95047
    y = (r * 0.2126 + g * 0.7152 + b * 0.0722) / 1.00000
    z = (r * 0.0193 + g * 0.1192 + b * 0.9505) / 1.08883
    
    # XYZ to LAB
    x = x ** (1/3) if x > 0.008856 else (7.787 * x) + 16/116
    y = y ** (1/3) if y > 0.008856 else (7.787 * y) + 16/116
    z = z ** (1/3) if z > 0.008856 else (7.787 * z) + 16/116
    
    return (116 * y - 16, 500 * (x - y), 200 * (y - z))

def delta_e(lab1, lab2):
    """Calculate Delta E (CIE 1976) color difference"""
    return np.sqrt(
        (lab1[0] - lab2[0]) ** 2 +
        (lab1[1] - lab2[1]) ** 2 +
        (lab1[2] - lab2[2]) ** 2
    )

def rgb_to_color_name(rgb, algorithm='lab'):
    """
    Find the closest Perler bead color using the specified algorithm.
    
    Args:
        rgb: RGB tuple (0-255)
        algorithm: 'rgb' for RGB Euclidean distance, 'lab' for CIELAB Delta E
    
    Returns:
        (color_name, color_rgb)
    """
    min_distance = float('inf')
    best_color = 'white'
    best_rgb = (255, 255, 255)
    
    r, g, b = int(rgb[0]), int(rgb[1]), int(rgb[2])
    
    if algorithm == 'lab':
        # 使用CIELAB Delta E算法（人眼感知更准确）
        target_lab = rgb_to_lab((r, g, b))
        
        for name, color_rgb in PERLER_COLORS.items():
            cr, cg, cb = color_rgb
            color_lab = rgb_to_lab((cr, cg, cb))
            distance = delta_e(target_lab, color_lab)
            
            if distance < min_distance:
                min_distance = distance
                best_color = name
                best_rgb = color_rgb
    else:
        # 使用RGB欧几里得距离算法
        for name, color_rgb in PERLER_COLORS.items():
            cr, cg, cb = color_rgb
            distance = np.sqrt(
                (r - cr) ** 2 +
                (g - cg) ** 2 +
                (b - cb) ** 2
            )
            
            if distance < min_distance:
                min_distance = distance
                best_color = name
                best_rgb = color_rgb
    
    return best_color, best_rgb


def quantize_image(image, max_colors=20, algorithm='lab'):
    # 保留alpha通道信息
    has_alpha = image.mode == 'RGBA'
    
    image = image.convert('RGBA')
    pixels = np.array(image)
    color_counts = {}
    
    height, width = pixels.shape[:2]
    for y in range(height):
        for x in range(width):
            rgba = pixels[y, x]
            rgb = tuple(rgba[:3])
            
            # 检查alpha值，透明区域不进行颜色量化
            if has_alpha and rgba[3] < 128:
                # 保持透明
                pixels[y, x] = [0, 0, 0, 0]
                continue
            
            color_name, mapped_rgb = rgb_to_color_name(rgb, algorithm=algorithm)
            pixels[y, x] = [mapped_rgb[0], mapped_rgb[1], mapped_rgb[2], 255]
            
            if color_name in color_counts:
                color_counts[color_name] += 1
            else:
                color_counts[color_name] = 1
    
    sorted_colors = sorted(color_counts.items(), key=lambda x: x[1], reverse=True)
    if len(sorted_colors) > max_colors:
        sorted_colors = sorted_colors[:max_colors]
    
    color_map = {name: PERLER_COLORS[name] for name, _ in sorted_colors}
    return Image.fromarray(pixels), color_map, color_counts


def create_perler_pattern(image, color_map, cell_size=20):
    width, height = image.size
    legend_width = 240
    total_width = width * cell_size + legend_width
    total_height = height * cell_size
    
    # 创建透明背景的图片 (RGBA模式)
    pattern = Image.new('RGBA', (total_width, total_height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(pattern)
    
    try:
        font = ImageFont.truetype('arial.ttf', 12)
    except:
        font = ImageFont.load_default()
    
    pixels = np.array(image)
    
    for y in range(height):
        for x in range(width):
            rgba = pixels[y, x]
            
            # 如果是透明像素（alpha < 128），跳过绘制
            if len(rgba) == 4 and rgba[3] < 128:
                continue
            
            rgb = tuple(rgba[:3])
            draw_x = x * cell_size
            draw_y = y * cell_size
            
            draw.rectangle([draw_x, draw_y, draw_x + cell_size, draw_y + cell_size], fill=rgb, outline=(0, 0, 0))
    
    legend_x = width * cell_size + 20
    legend_y = 20
    
    # 绘制图例白色背景
    legend_width = 220
    legend_height = 30 + len(color_map) * 30 + 10
    draw.rectangle([legend_x, legend_y, legend_x + legend_width, legend_y + legend_height], fill=(255, 255, 255))
    
    draw.text((legend_x, legend_y), "Color Legend", fill=(0, 0, 0), font=font)
    legend_y += 30
    
    for color_name, rgb in color_map.items():
        draw.rectangle([legend_x, legend_y, legend_x + 20, legend_y + 20], fill=rgb, outline=(0, 0, 0))
        draw.text((legend_x + 25, legend_y + 2), color_name, fill=(0, 0, 0), font=font)
        legend_y += 30
    
    return pattern


def save_color_list(color_counts, output_path):
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write("=== Perler Bead Pattern - Color List ===\n\n")
        f.write("Total colors: %d\n" % len(color_counts))
        f.write("Total beads: %d\n\n" % sum(color_counts.values()))
        f.write("Color\tCount\tRGB Value\n")
        f.write("-" * 60 + "\n")
        
        sorted_colors = sorted(color_counts.items(), key=lambda x: x[1], reverse=True)
        
        for color_name, count in sorted_colors:
            rgb = PERLER_COLORS[color_name]
            f.write("%-15s\t%d\t%s\n" % (color_name, count, rgb))


def main():
    parser = argparse.ArgumentParser(description='PNG to Perler bead pattern converter')
    parser.add_argument('input', help='Input PNG image path')
    parser.add_argument('-o', '--output', help='Output pattern path (default: input_pattern.png)')
    parser.add_argument('-s', '--size', type=int, default=20, help='Cell size in pixels (default: 20)')
    parser.add_argument('-c', '--colors', type=int, default=20, help='Max number of colors (default: 20)')
    parser.add_argument('-r', '--resize', type=int, help='Resize image to this dimension while maintaining aspect ratio')
    parser.add_argument('-a', '--algorithm', choices=['rgb', 'lab'], default='lab', 
                        help='Color matching algorithm: rgb (Euclidean) or lab (Delta E, default)')
    
    args = parser.parse_args()
    
    if not os.path.exists(args.input):
        print("Error: Input file not found")
        return
    
    if args.output:
        output_pattern = args.output
    else:
        base_name = os.path.splitext(args.input)[0]
        output_pattern = "%s_pattern.png" % base_name
    
    output_list = os.path.splitext(output_pattern)[0] + "_colors.txt"
    
    print("Processing: %s" % args.input)
    
    try:
        image = Image.open(args.input)
        print("Original size: %s" % str(image.size))
    except Exception as e:
        print("Error: Cannot read image - %s" % e)
        return
    
    # 图片大小限制：超过120x120不允许生成
    max_size = 120
    width, height = image.size
    if width > max_size or height > max_size:
        print("Error: Image size exceeds limit!")
        print("Current size: %dx%d" % (width, height))
        print("Maximum allowed: %dx%d" % (max_size, max_size))
        return
    
    if args.resize:
        original_width, original_height = image.size
        if original_width > original_height:
            new_width = args.resize
            new_height = int(args.resize * original_height / original_width)
        else:
            new_height = args.resize
            new_width = int(args.resize * original_width / original_height)
        
        image = image.resize((new_width, new_height), Image.LANCZOS)
        print("Resized to: %s" % str(image.size))
    
    print("Quantizing colors...")
    print("Using algorithm: %s" % args.algorithm)
    quantized_image, color_map, color_counts = quantize_image(image, max_colors=args.colors, algorithm=args.algorithm)
    
    print("Colors used: %d" % len(color_map))
    
    print("Generating pattern...")
    pattern = create_perler_pattern(quantized_image, color_map, cell_size=args.size)
    
    pattern.save(output_pattern)
    print("Pattern saved: %s" % output_pattern)
    
    save_color_list(color_counts, output_list)
    print("Color list saved: %s" % output_list)
    
    print("\n=== Color Statistics ===")
    sorted_colors = sorted(color_counts.items(), key=lambda x: x[1], reverse=True)
    for color_name, count in sorted_colors:
        print("  %-15s: %d beads" % (color_name, count))
    
    print("\nDone!")


if __name__ == '__main__':
    main()
