import cv2
import argparse
import os

def convert_image(image_path, output_path=None, negative=False, threshold=None):
    """
    Convert an RGB image to grayscale or negative using OpenCV.

    Args:
        image_path (str): Path to the input RGB image.
        output_path (str, optional): Path to save the output image.
            If None, saves with '_grayscale' or '_negative' suffix.
        negative (bool): If True, convert image to negative.
        threshold (int | None): Binary threshold value (0-255) for grayscale mode.

    Returns:
        None
    """
    # Load the image
    image = cv2.imread(image_path)

    if image is None:
        print(f"Error: Could not load image from {image_path}")
        return

    if negative:
        if threshold is not None:
            print("Note: --threshold is ignored when --negative is used.")
        # Convert to negative by inverting pixel values.
        output_image = 255 - image
        suffix = "_negative"
    else:
        # Convert to grayscale
        gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        if threshold is None:
            output_image = gray_image
            suffix = "_grayscale"
        else:
            _, output_image = cv2.threshold(gray_image, threshold, 255, cv2.THRESH_BINARY)
            suffix = f"_threshold_{threshold}"

    # Determine output path
    if output_path is None:
        base, ext = os.path.splitext(image_path)
        output_path = f"{base}{suffix}{ext}"

    # Save the output image
    cv2.imwrite(output_path, output_image)
    print(f"Image saved to: {output_path}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Convert RGB image to grayscale or negative using OpenCV")
    parser.add_argument("image_path", help="Path to the input RGB image")
    parser.add_argument("-o", "--output", help="Path to save the output image (optional)")
    parser.add_argument(
        "-n",
        "--negative",
        action="store_true",
        help="Convert to negative image instead of grayscale",
    )
    parser.add_argument(
        "-t",
        "--threshold",
        type=int,
        help="Apply binary threshold (0-255) in grayscale mode",
    )

    args = parser.parse_args()

    if args.threshold is not None and not 0 <= args.threshold <= 255:
        parser.error("--threshold must be between 0 and 255")

    convert_image(
        args.image_path,
        args.output,
        negative=args.negative,
        threshold=args.threshold,
    )
# usage
# for negative :    python convert_to_grayscale.py /path/to/IMG.jpg -o output.jpg -n
# for grayscale :    python convert_to_grayscale.py /path/to/IMG.jpg -o output.jpg
# gor grayscale with threshold :   python convert_to_grayscale.py /path/to/IMG.jpg -o output.jpg -t [0-255]