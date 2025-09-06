def organize_images(image_directory):
    import os
    from pathlib import Path

    # Create a directory for organized images if it doesn't exist
    organized_dir = Path(image_directory) / "Fetched_Images"
    organized_dir.mkdir(exist_ok=True)

    # Move images to the organized directory
    for image_file in Path(image_directory).glob("*.*"):
        if image_file.is_file():
            # Check for duplicates
            new_file_path = organized_dir / image_file.name
            if new_file_path.exists():
                print(f"Duplicate found: {image_file.name}. Skipping.")
            else:
                image_file.rename(new_file_path)
                print(f"Moved: {image_file.name} to {organized_dir}")

def main():
    image_directory = "images"  # Directory where images are stored
    organize_images(image_directory)

if __name__ == "__main__":
    main()