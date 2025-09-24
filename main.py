import os
import argparse


def create_random_file(filename, size_mb):
    """
    Creates a file of a specified size in megabytes and fills it with random data.

    Args:
        filename (str): The name of the file to create (e.g., 'test_image.jpg').
        size_mb (float): The desired size of the file in megabytes.
    """
    size_bytes = int(size_mb * 1024 * 1024)

    try:
        with open(filename, "wb") as f:
            chunk_size = 1024 * 1024
            bytes_written = 0

            print(f"Creating file '{filename}' of size {size_mb} MB...")

            while bytes_written < size_bytes:
                remaining_bytes = size_bytes - bytes_written
                bytes_to_write = min(chunk_size, remaining_bytes)

                random_data = os.urandom(bytes_to_write)
                f.write(random_data)

                bytes_written += bytes_to_write

        print(
            f"Created '{filename}' ({os.path.getsize(filename) / (1024 * 1024):.2f} MB)."
        )

    except IOError as e:
        print(f"Error: Could not create the file. {e}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Create a file of a specific size with random data to simulate a corrupt file"
    )
    parser.add_argument(
        "filename",
        type=str,
        help="The name and extension for the output file (e.g., 'document.pdf').",
    )
    parser.add_argument(
        "size", type=float, help="The desired file size in megabytes (e.g., 5.5)."
    )

    args = parser.parse_args()

    create_random_file(args.filename, args.size)
