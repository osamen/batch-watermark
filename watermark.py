#!/usr/bin/env python3
"""
Batch Image Watermarking Tool
Similar to jiashuiyin.com but local, privacy-first, unlimited images

Usage:
  python3 batch_watermark.py <input_dir> --text "Your Watermark" [options]
  
Examples:
  # Tile pattern across images
  python3 batch_watermark.py /tmp/images --text "© Islam Amin" --mode tile --density 3
  
  # Corner watermark
  python3 batch_watermark.py /tmp/images --text "marginandmedia.com" --position bottom-right --opacity 50
  
  # Custom styling
  python3 batch_watermark.py /tmp/images --text "DRAFT" --color red --size 72 --opacity 30
"""

import os
import sys
import argparse
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import textwrap

class WatermarkTool:
    def __init__(self, text, mode='tile', position='center', density=3, 
                 color='white', font_size=48, opacity=50, angle=-45):
        """
        Initialize watermark configuration
        
        Args:
            text: Watermark text
            mode: 'tile' (repeating pattern) or 'single' (one placement)
            position: For single mode - 'center', 'top-left', 'top-right', 'bottom-left', 'bottom-right'
            density: For tile mode - spacing multiplier (1=dense, 5=sparse)
            color: Text color (name or hex)
            font_size: Font size in pixels
            opacity: 0-100 transparency (0=invisible, 100=solid)
            angle: Rotation angle for tile mode (-45 is diagonal)
        """
        self.text = text
        self.mode = mode
        self.position = position
        self.density = density
        self.color = self._parse_color(color)
        self.font_size = font_size
        self.opacity = int((opacity / 100) * 255)
        self.angle = angle
        
        # Load font
        try:
            self.font = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf", font_size)
        except:
            self.font = ImageFont.load_default()
    
    def _parse_color(self, color):
        """Parse color name or hex to RGB"""
        colors = {
            'white': (255, 255, 255),
            'black': (0, 0, 0),
            'red': (255, 0, 0),
            'green': (0, 255, 0),
            'blue': (0, 0, 255),
            'yellow': (255, 255, 0),
            'gray': (128, 128, 128)
        }
        
        if color.lower() in colors:
            return colors[color.lower()]
        elif color.startswith('#'):
            # Hex color
            hex_color = color.lstrip('#')
            return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
        else:
            return (255, 255, 255)  # Default white
    
    def _create_tile_watermark(self, width, height):
        """Create tile pattern watermark overlay"""
        # Create transparent overlay
        overlay = Image.new('RGBA', (width, height), (0, 0, 0, 0))
        draw = ImageDraw.Draw(overlay)
        
        # Get text dimensions
        bbox = draw.textbbox((0, 0), self.text, font=self.font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        
        # Calculate spacing based on density
        spacing_x = text_width * self.density
        spacing_y = text_height * self.density
        
        # Draw tiled text
        for y in range(-text_height, height + text_height, int(spacing_y)):
            for x in range(-text_width, width + text_width, int(spacing_x)):
                # Create temporary surface for rotated text
                temp = Image.new('RGBA', (int(text_width * 2), int(text_height * 2)), (0, 0, 0, 0))
                temp_draw = ImageDraw.Draw(temp)
                
                # Draw text with opacity
                temp_draw.text(
                    (text_width // 2, text_height // 2),
                    self.text,
                    fill=(*self.color, self.opacity),
                    font=self.font
                )
                
                # Rotate if angle specified
                if self.angle != 0:
                    temp = temp.rotate(self.angle, expand=True)
                
                # Paste onto overlay
                overlay.alpha_composite(temp, (x, y))
        
        return overlay
    
    def _create_single_watermark(self, width, height):
        """Create single positioned watermark"""
        overlay = Image.new('RGBA', (width, height), (0, 0, 0, 0))
        draw = ImageDraw.Draw(overlay)
        
        # Get text dimensions
        bbox = draw.textbbox((0, 0), self.text, font=self.font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        
        # Calculate position
        margin = 50  # Pixels from edge
        
        positions = {
            'center': (width // 2 - text_width // 2, height // 2 - text_height // 2),
            'top-left': (margin, margin),
            'top-right': (width - text_width - margin, margin),
            'bottom-left': (margin, height - text_height - margin),
            'bottom-right': (width - text_width - margin, height - text_height - margin),
            'top-center': (width // 2 - text_width // 2, margin),
            'bottom-center': (width // 2 - text_width // 2, height - text_height - margin)
        }
        
        pos = positions.get(self.position, positions['center'])
        
        # Draw text
        draw.text(pos, self.text, fill=(*self.color, self.opacity), font=self.font)
        
        return overlay
    
    def apply(self, image_path, output_path):
        """Apply watermark to single image"""
        try:
            # Open image
            img = Image.open(image_path).convert('RGBA')
            width, height = img.size
            
            # Create watermark overlay
            if self.mode == 'tile':
                overlay = self._create_tile_watermark(width, height)
            else:
                overlay = self._create_single_watermark(width, height)
            
            # Composite
            watermarked = Image.alpha_composite(img, overlay)
            
            # Convert back to RGB if needed (for JPEG)
            if output_path.lower().endswith('.jpg') or output_path.lower().endswith('.jpeg'):
                watermarked = watermarked.convert('RGB')
            
            # Save
            watermarked.save(output_path, quality=95)
            return True
            
        except Exception as e:
            print(f"Error processing {image_path}: {e}")
            return False
    
    def batch_process(self, input_dir, output_dir=None, recursive=False):
        """Process all images in directory"""
        
        # Default output directory
        if output_dir is None:
            output_dir = f"{input_dir}_watermarked"
        
        os.makedirs(output_dir, exist_ok=True)
        
        # Supported formats
        formats = {'.jpg', '.jpeg', '.png', '.webp', '.bmp', '.tiff'}
        
        # Find all images
        input_path = Path(input_dir)
        if recursive:
            image_files = [f for f in input_path.rglob('*') if f.suffix.lower() in formats]
        else:
            image_files = [f for f in input_path.glob('*') if f.suffix.lower() in formats]
        
        if not image_files:
            print(f"No images found in {input_dir}")
            return []
        
        print(f"🎨 Batch Watermarking")
        print(f"{'='*60}")
        print(f"Input:  {input_dir}")
        print(f"Output: {output_dir}")
        print(f"Images: {len(image_files)}")
        print(f"Mode:   {self.mode}")
        if self.mode == 'tile':
            print(f"Density: {self.density}")
        else:
            print(f"Position: {self.position}")
        print(f"Text:   {self.text}")
        print(f"Color:  {self.color} (opacity {int(self.opacity/255*100)}%)")
        print(f"{'='*60}\n")
        
        # Process each image
        processed = []
        for i, img_path in enumerate(image_files, 1):
            output_path = Path(output_dir) / img_path.name
            
            print(f"[{i}/{len(image_files)}] {img_path.name}...", end=' ')
            
            if self.apply(str(img_path), str(output_path)):
                print("✅")
                processed.append(str(output_path))
            else:
                print("❌")
        
        print(f"\n{'='*60}")
        print(f"✅ Processed {len(processed)}/{len(image_files)} images")
        print(f"📁 Output: {output_dir}")
        print(f"{'='*60}")
        
        return processed


def main():
    parser = argparse.ArgumentParser(
        description='Batch Image Watermarking Tool - Local, private, unlimited',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=textwrap.dedent('''
        Examples:
          # Tile watermark (default)
          python3 batch_watermark.py /tmp/images --text "© Islam Amin"
          
          # Corner watermark
          python3 batch_watermark.py /tmp/images --text "marginandmedia.com" --mode single --position bottom-right
          
          # Custom style
          python3 batch_watermark.py /tmp/images --text "DRAFT" --color red --size 72 --opacity 30
          
          # Dense tile pattern
          python3 batch_watermark.py /tmp/images --text "CONFIDENTIAL" --density 2 --angle -30
        ''')
    )
    
    parser.add_argument('input_dir', help='Directory containing images')
    parser.add_argument('--text', '-t', required=True, help='Watermark text')
    parser.add_argument('--output', '-o', help='Output directory (default: input_dir_watermarked)')
    parser.add_argument('--mode', '-m', choices=['tile', 'single'], default='tile', 
                       help='Watermark mode (default: tile)')
    parser.add_argument('--position', '-p', 
                       choices=['center', 'top-left', 'top-right', 'bottom-left', 'bottom-right', 
                               'top-center', 'bottom-center'],
                       default='bottom-right',
                       help='Position for single mode (default: bottom-right)')
    parser.add_argument('--density', '-d', type=float, default=3.0,
                       help='Tile density (1=dense, 5=sparse, default: 3)')
    parser.add_argument('--color', '-c', default='white',
                       help='Text color (name or #hex, default: white)')
    parser.add_argument('--size', '-s', type=int, default=48,
                       help='Font size in pixels (default: 48)')
    parser.add_argument('--opacity', type=int, default=50,
                       help='Opacity 0-100 (default: 50)')
    parser.add_argument('--angle', type=int, default=-45,
                       help='Rotation angle for tile mode (default: -45)')
    parser.add_argument('--recursive', '-r', action='store_true',
                       help='Process subdirectories recursively')
    
    args = parser.parse_args()
    
    # Validate input directory
    if not os.path.isdir(args.input_dir):
        print(f"Error: {args.input_dir} is not a directory")
        sys.exit(1)
    
    # Create watermark tool
    tool = WatermarkTool(
        text=args.text,
        mode=args.mode,
        position=args.position,
        density=args.density,
        color=args.color,
        font_size=args.size,
        opacity=args.opacity,
        angle=args.angle
    )
    
    # Process
    tool.batch_process(args.input_dir, args.output, args.recursive)


if __name__ == "__main__":
    main()
