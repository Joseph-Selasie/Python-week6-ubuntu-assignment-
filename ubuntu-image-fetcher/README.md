# Ubuntu Image Fetcher

## Overview
The Ubuntu Image Fetcher is a simple Python application that allows users to download images from user-provided URLs and organizes them in a dedicated directory. This project is designed to be user-friendly and efficient, handling errors gracefully and preventing duplicate downloads.

## Features
- Fetch images from URLs provided by the user.
- Organize downloaded images in a specified directory.
- Handle HTTP errors and invalid URLs.
- Prevent duplicate downloads.

## Project Structure
```
ubuntu-image-fetcher
├── src
│   ├── fetcher.py       # Main logic for fetching images
│   ├── organizer.py     # Functions for organizing downloaded images
│   └── utils.py         # Utility functions for supporting operations
├── images               # Directory for storing fetched images
├── requirements.txt     # List of dependencies
└── README.md            # Project documentation
```

## Installation
1. Clone the repository:
   ```
   git clone <repository-url>
   cd ubuntu-image-fetcher
   ```

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

## Usage
1. Run the image fetcher:
   ```
   python src/fetcher.py
   ```

2. Follow the prompts to enter the image URL you wish to download.

3. The images will be saved in the `images` directory, organized to prevent duplicates.

## Dependencies
- requests

## Contributing
Contributions are welcome! Please feel free to submit a pull request or open an issue for any suggestions or improvements.

## License
This project is licensed under the MIT License. See the LICENSE file for more details.